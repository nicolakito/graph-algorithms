class Edge:
    """Represent an undirected edge for graph theory algorithms

    Save his startnode, endnode and value.
    If the class will initialize without a value, the value is 1.

    Attributes
    ----------
    start : Node
        Represent the startnode
    end : Node
        Represent the endnode
    value : int
        Represent the value of the edge
    """

    def __init__(self, start, end, value=1):
        self.start = start
        self.end = end
        self.value = value
        start.add_edge(self)
        end.add_edge(self)

    def get_value(self):
        """Get the name of the node
    
        Returns
        -------
        int
            Value of the edge.
        """

        return self.value

    def get_other_node(self, current_node):
        """Find the other node

        Parameters
        ----------
        current_node : Node
            The current Node
        
        Returns
        -------
        Node
            The other Node
        """

        if current_node == self.start:
            return self.end
        else:
            return self.start