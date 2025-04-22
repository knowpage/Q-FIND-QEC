import json
import os


class BaseNet:
    @staticmethod
    def __read_txt_topo(input_file):
        nodes = []
        edges = []
        leftset = []
        rightset = []

        with open(input_file) as f:
            nodes = json.loads(f.readline())
            edges = json.loads(f.readline())
            edges = [(edge[0], edge[1]) for edge in edges]
            leftset = json.loads(f.readline())
            rightset = json.loads(f.readline())

        return nodes, edges, leftset, rightset

    def __init__(self, input_file):
        nodes, edges, leftset, rightset = self.__read_txt_topo(input_file)

        self.network = [nodes, edges]
        self.leftset = leftset
        self.rightset = rightset


# Japan Backbone network
class Net(BaseNet):
    JP_TOPO_LOC = os.path.join(os.path.dirname(__file__), 'network_topology', 'jp.txt')

    def __init__(self):
        super().__init__(self.JP_TOPO_LOC)


# US Backbone network
class USNet(BaseNet):
    US_TOPO_LOC = os.path.join(os.path.dirname(__file__), 'network_topology', 'us.txt')

    def __init__(self):
        super().__init__(self.US_TOPO_LOC)
