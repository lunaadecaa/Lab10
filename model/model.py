from database.dao import DAO
import networkx as nx

from model.bonifico import Bonifico
from model.filiale import Filiale


class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None
        self.G = nx.Graph()

    def costruisci_grafo(self, threshold):
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi) presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """

        archi=self.get_all_edges()
        nodi=self.get_num_nodes()
        archi_validi=[]
        for a in archi:
            if a[2]>=threshold:
                self.G.add_edge(a[0], a[1], weight=a[2])
                archi_validi.append((a[0],a[1],a[2]))
        num_archi=self.get_num_edges()
        return num_archi,nodi,archi_validi








    def get_num_edges(self):
        """
        Restituisce il numero di Collegamenti (edges) del grafo
        :return: numero di edges del grafo
        """
        archi=self.get_all_edges()
        num_archi=len(archi)
        return num_archi


    def get_num_nodes(self):
        """
        Restituisce il numero di Filiali (nodi) del grafo
        :return: numero di nodi del grafo
        """
        filiali=DAO.get_filiali()
        for filiale in filiali:
            if self._nodes is None:
                self._nodes = 1
            else:
                self._nodes+=1
                self.G.add_node(filiale)
        return self._nodes

    def get_all_edges(self):
        """
        Restituisce tutti i Collegamenti (gli edges) con i corrispondenti pesi
        :return: gli edges del grafo con gli attributi (il weight)
        """

        arc=DAO.get_archi()
        if self._edges is None:
            self._edges=[]
            for a in arc.values():

                self._edges.append((a[0],a[1],a[2]))

        return self._edges

