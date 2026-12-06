import networkx as nx
from database.dao import DAO


class Model:
    def __init__(self):
        self.G = nx.Graph()

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        # TODO
        stazioni = DAO.get_stazioni_collegate(year)
        tratte = DAO.get_tratte(year)
        self.G.clear()
        id_map = {s.id: s for s in stazioni}
        self.G.add_nodes_from(stazioni) # per aggiungere una lista usi add._nodes_from()
        for t in tratte:
            s1 = id_map[t.id_stazione1]
            s2 = id_map[t.id_stazione2]
            self.G.add_edge(s1,s2)
        return self.G




    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        # TODO
        return list(self.G.nodes()) #mettiamo questo anziché pk il controller si aspetta la lista non un numero self.G.number_of_nodes()



    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        # TODO
        return self.G.degree(node) #funzione default da sapere (non so se è utilizzabile all'esame)


    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        # TODO
        return nx.number_connected_components(self.G) #funzione default da sapere (non so se è utilizzabile all'esame)

    def get_reachable(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.

        ESEMPIO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        b = self.get_reachable_recursive(start)

        return a
        """

        # TODO
        """albero = nx.dfs_tree(self.G,start)
        return albero"""
        da_visitare = [start]
        visitata = []
        for r in range(self.G.number_of_nodes()):
            for k in da_visitare:
                if k not in visitata:
                    visitata.append(k)

                    for vicino in self.G.neighbors(k):
                        if vicino not in visitata and vicino not in da_visitare:
                            da_visitare.append(vicino)
        risultato = []
        for n in visitata:
            if n != start:
                risultato.append(n)

        return risultato
