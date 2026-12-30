from graph import Node, Edge

def prim(nodes:list[Node]) -> list[Edge]:
    """ Implement the prim algorithm with a min function

    Parameters
    ----------
    nodes : list[Node]
        The list of all nodes in the graph

    Return
    ------
    list[Edge]:
        The list of the MST
    """
    if not nodes: return []
    start_node = nodes[0]
    visited_nodes = {start_node}
    mst_edges = []
    
    possible_edges = start_node.get_edges().copy()

    while possible_edges and len(visited_nodes) < len(nodes):
        smallest_edge = min(possible_edges, 
                            key = lambda edge: edge.get_value())
        possible_edges.remove(smallest_edge)
        if smallest_edge.end not in visited_nodes:
            visited_nodes.add(smallest_edge.end)
            mst_edges.append(smallest_edge)

            for edge in smallest_edge.end.get_edges():
                if edge.end not in visited_nodes:
                    possible_edges.append(edge)
    return mst_edges