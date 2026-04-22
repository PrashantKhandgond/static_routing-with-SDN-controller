# 🚀 SDN Static Routing using POX & Mininet

## 📌 Project Overview

This project demonstrates Static Routing in Software Defined Networking
(SDN) using POX controller and Mininet emulator.

-   2 Switches (S1, S2)
-   2 Hosts (H1, H2)

------------------------------------------------------------------------

## 🏗️ Network Topology

H1 ─── S1 ─── S2 ─── H2

------------------------------------------------------------------------

## 📂 Project Files

-   static_routing.py → POX controller
-   topo.py → Mininet topology

------------------------------------------------------------------------

## ⚙️ Execution Steps

### 1. Start Controller

cd \~/sdn_static_routing/pox ./pox.py forwarding.static_routing

### 2. Start Mininet

cd \~/sdn_static_routing sudo mn --custom topo.py --topo mytopo
--controller remote

### 3. Test Connectivity

pingall\
Expected: 0% dropped

### 4. Add Flow Rules

sudo ovs-ofctl add-flow s1 in_port=1,actions=output:2\
sudo ovs-ofctl add-flow s1 in_port=2,actions=output:1\
sudo ovs-ofctl add-flow s2 in_port=1,actions=output:2\
sudo ovs-ofctl add-flow s2 in_port=2,actions=output:1

### 5. Dump Flow Tables

sudo ovs-ofctl dump-flows s1\
sudo ovs-ofctl dump-flows s2

### 6. Delete Flows

sudo ovs-ofctl del-flows s1\
sudo ovs-ofctl del-flows s2

### 7. Reinstall Flows

sudo ovs-ofctl add-flow s1 in_port=1,actions=output:2\
sudo ovs-ofctl add-flow s1 in_port=2,actions=output:1\
sudo ovs-ofctl add-flow s2 in_port=1,actions=output:2\
sudo ovs-ofctl add-flow s2 in_port=2,actions=output:1

------------------------------------------------------------------------

## 📸 Screenshots

![Controller](controller_start.png)\
![Switch](switch_connection.png)\
![Mininet](mininet_topology_start.png)\
![Ping Success](ping_success.png)\
![Ping Failure](ping_failure.png)\
![Add Flow](add_flow_rules.png)\
![Delete Flow](delete_flow_rules.png)\
![Flow Table](flow_table_output.png)\
![Reinstall](flow_reinstallation.png)

------------------------------------------------------------------------

## ✅ Conclusion

This project demonstrates static routing using SDN with centralized
control.
