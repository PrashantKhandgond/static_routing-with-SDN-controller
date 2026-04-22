"""
static_router_2sw_2host.py – POX Static Routing (2 Switch, 2 Host)
"""

from pox.core import core
from pox.lib.util import dpid_to_str
import pox.openflow.libopenflow_01 as of
from pox.lib.addresses import IPAddr
import time

log = core.getLogger()

# Switch IDs
DPID_S1 = 1
DPID_S2 = 2

# Port Mapping
PORT = {
    "s1_to_h1": 1,
    "s1_to_s2": 2,

    "s2_to_s1": 1,
    "s2_to_h2": 2,
}

# Host IPs
HOST = {
    "h1": IPAddr("10.0.0.1"),
    "h2": IPAddr("10.0.0.2"),
}


# ───────── FLOW INSTALL ─────────
def _install_flow(conn, src, dst, port):
    msg = of.ofp_flow_mod()
    msg.priority = 100
    msg.match.dl_type = 0x0800
    msg.match.nw_src = src
    msg.match.nw_dst = dst
    msg.actions.append(of.ofp_action_output(port=port))
    conn.send(msg)


# ───────── CLEAR FLOWS ─────────
def _clear_flows(conn):
    msg = of.ofp_flow_mod()
    msg.command = of.OFPFC_DELETE
    conn.send(msg)


# ───────── ARP ─────────
def _install_arp(conn):
    msg = of.ofp_flow_mod()
    msg.priority = 10
    msg.match.dl_type = 0x0806
    msg.actions.append(of.ofp_action_output(port=of.OFPP_FLOOD))
    conn.send(msg)


# ───────── TABLE MISS ─────────
def _install_miss(conn):
    msg = of.ofp_flow_mod()
    msg.priority = 0
    msg.actions.append(of.ofp_action_output(port=of.OFPP_CONTROLLER))
    conn.send(msg)


# ───────── SWITCH CONFIG ─────────
def _configure_s1(conn):
    log.info("Configuring S1")

    _install_flow(conn, HOST["h1"], HOST["h2"], PORT["s1_to_s2"])
    _install_flow(conn, HOST["h2"], HOST["h1"], PORT["s1_to_h1"])

    _install_arp(conn)


def _configure_s2(conn):
    log.info("Configuring S2")

    _install_flow(conn, HOST["h1"], HOST["h2"], PORT["s2_to_h2"])
    _install_flow(conn, HOST["h2"], HOST["h1"], PORT["s2_to_s1"])

    _install_arp(conn)


SWITCH_HANDLERS = {
    DPID_S1: _configure_s1,
    DPID_S2: _configure_s2,
}


# ───────── MAIN CONTROLLER ─────────
class StaticRouter(object):

    def __init__(self):
        core.openflow.addListeners(self)
        self.connections = {}
        log.info("Static Router Started (2S-2H)")

    def _handle_ConnectionUp(self, event):
        dpid = event.dpid
        conn = event.connection

        self.connections[dpid] = conn
        log.info("Switch connected: %s", dpid_to_str(dpid))

        time.sleep(1)

        _install_miss(conn)

        handler = SWITCH_HANDLERS.get(dpid)
        if handler:
            handler(conn)

    def _handle_ConnectionDown(self, event):
        self.connections.pop(event.dpid, None)
        log.warning("Switch disconnected")

    # 🔥 REGRESSION FUNCTION
    def reinstall_all(self):
        log.info("Reinstalling flows (clean)")
        for dpid, conn in self.connections.items():
            _clear_flows(conn)
            time.sleep(0.3)
            _install_miss(conn)

            handler = SWITCH_HANDLERS.get(dpid)
            if handler:
                handler(conn)


def launch():
    core.registerNew(StaticRouter)
