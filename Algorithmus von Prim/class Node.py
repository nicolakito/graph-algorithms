
class Node:
    """Represent a node for graph theory algorithms

    Save his edges in a python list. At the initialisation
    the list of edges is empty.

    Attributes
    ----------
    name : str
        Represent the name of the node

    list_of_edges : list
        The list with the connected edges
    """

    def __init__(self, name):
        self.list_of_edges = []
        self.name = name

    def get_name(self):
        """Get the name of the node

        Returns
        -------
        str
            Name of the node.
        """

        return self.name

    def get_edges(self):
        """Get the list of all edges
        
        Returns
        -------
            list
                List of the edges.
        """
        
        return self.list_of_edges

    def add_edge(self, edge):
        """Add the edge to the list of edges

        Parameters
        ----------
        edge : Edge
            An edge.
        """
         
        self.list_of_edges.append(edge)

    def remove_edge(self, edge):
        """Remove the edge in the list of edges
        
        Parameters
        ----------
        edge : Edge
            The removed edge.
        """
        
        self.list_of_edges.remove(edge)