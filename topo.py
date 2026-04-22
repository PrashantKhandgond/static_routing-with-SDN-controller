from mininet.topo import Topo

class StaticRoutingTopo(Topo):

    def build(self):

        # Create switches
        s1 = self.addSwitch('s1')
        s2 = self.addSwitch('s2')

        # Create hosts
        h1 = self.addHost('h1')
        h2 = self.addHost('h2')

        # Create links
        self.addLink(h1, s1)
        self.addLink(s1, s2)
        self.addLink(s2, h2)


topos = {
    'mytopo': StaticRoutingTopo
}
