from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .edge import Edge


class Node:
    """Represent a node for graph theory algorithms.

    Save his edges in a python list. At the initialisation
    the list of edges is empty.

    Attributes
    ----------
    name : str
        Represent the name of the node.

    list_of_edges : list
        The list with the connected edges.
    """

    def __init__(self, name:str) -> None:
        self.list_of_edges:list[Edge] = []
        self.name = name

    def get_name(self) -> str:
        """Get the name of the node.

        Returns
        -------
        str
            Name of the node.
        """

        return self.name

    def get_edges(self) -> list[Edge]:
        """Get the list of all edges.
        
        Returns
        -------
            list
                List of the edges.
        """
        
        return self.list_of_edges

    def add_edge(self, edge:Edge) -> None:
        """Add the edge to the list of edges if not already present.

        Parameters
        ----------
        edge : Edge
            An edge.
        """

        if edge not in self.list_of_edges:
            self.list_of_edges.append(edge)

    def remove_edge(self, edge:Edge) -> None:
        """Remove the edge in the list of edges if present.
        
        Parameters
        ----------
        edge : Edge
            The removed edge.
        """

        if edge in self.list_of_edges:
            self.list_of_edges.remove(edge)