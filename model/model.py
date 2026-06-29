import networkx as nx

from database.DAO import *


class Model:
    def __init__(self):
        self._airports=DAO.getAllAirports()
        self._idMapAirports = {}
        for a in self._airports:
            self._idMapAirports[a.ID]=a
        self._graph = nx.Graph()



    def buildGraphPesato(self,minimo):
        self._graph.clear()
        nodes = DAO.getAllAirportsPesati(minimo,self._idMapAirports)
        self._graph.add_nodes_from(nodes)
        self.addEdges()


    def addEdges(self):
        allTratte=DAO.getAllEdgesv1(self._idMapAirports)
        for t in allTratte:
            if t.aereoportoP in self._graph and t.aereoportoA in self._graph:
                if self._graph.has_edge(t.aereoportoP, t.aereoportoA):
                    self._graph[t.aereoportoA][t.aereoportoP]["weight"]+=t.peso
                self._graph.add_edge(t.aereoportoP, t.aereoportoA, weight=t.peso)


    def getNodes(self):
        return self._graph.nodes





































    def getNumNodi(self):
        return len(self._graph.nodes)
    def getNumArchi(self):
        return len(self._graph.edges)



