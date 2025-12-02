# Name:  - Rey Snyder <br>
# Peers:  - N/A <br>
# References:  - N/A <br>
from collections import deque

#### DO NOT EDIT - START ####
def POL_helper():
    print("File Imported")
#### DO NOT EDIT - END ####

# Part 1: DAG2UG
def convertDAGToUG(dag_graph:dict) -> dict:  
    """ Concerts directed graph to undirected graph

        :param dag_graph: (dict) Graph to convert
        :return: (dict) Undirected graph of given dag_graph

        >>> graph = {}
        >>> graph["you"] = ["alice", "bob"]
        >>> graph["bob"] = ["peggy"]
        >>> convertDAGToUG(graph)
        {'you': ['alice', 'bob'], 'bob': ['you', 'peggy'], 'alice': ['you'], 'peggy': ['bob']}
    """
    if dag_graph is None: return None
    new_graph = {}           
    for node in dag_graph:
        new_graph[node] = []

    for node, neighbors in dag_graph.items():
        for neighbor in neighbors:
            if not neighbor in new_graph[node]:
                new_graph[node].append(neighbor)
            
            if neighbor not in new_graph:
                new_graph[neighbor] = []

            if not node in new_graph[neighbor]:
                new_graph[neighbor].append(node)
    return new_graph
 
# Part 2: BFS            
def findBFSPath(graph:dict, start_node:str, end_node:str) -> list:
    """ Uses BFS to find the shortest path between two given nodes

        :param graph: (dict) Graph to search through
        :param start_node: (dict) Starting node
        :param end_node: (dict) Ending node
        :return: (list) Path from start_node to end_node or [] if no path is found

        >>> graph = {}
        >>> graph["you"] = ["bob"]
        >>> graph["bob"] = ["peggy"]
        >>> findBFSPath(graph, "you", "peggy")
        ['you', 'bob', 'peggy']
    """
    if graph == None or len(graph) == 0 or start_node not in graph or end_node not in graph: return []
    search_queue = deque()
    search_queue.append([start_node])
    searched = []
    while search_queue:
        path = search_queue.popleft()
        curr = path[len(path) - 1]
        if curr == end_node:
            return path
        if not curr in searched:
            searched.append(curr)
            for neighbor in graph[curr]:
                if neighbor not in graph:
                    graph[neighbor] = []
                new_path = path + [neighbor]
                search_queue.append(new_path)
    return [] 


# Part 3: ISCYCLIC
def isCyclic(graph:dict) -> bool:
    """ Uses BFS to see if a given directed graph contains any cycled

        :param graph: (dict) Graph to search through
        :return: (bool) True if there are cycles, false otherwise

        >>> graph = {}
        >>> graph["you"] = ["bob"]
        >>> graph["bob"] = ["peggy"]
        >>> isCyclic(graph)
        False
        >>> graph = {}
        >>> graph["you"] = ["bob"]
        >>> graph["bob"] = ["you"]
        >>> isCyclic(graph)
        True
    """
    if graph is None: return False
    for node in graph:
        search_queue = deque()
        search_queue.append([node])
        searched = []
        while search_queue:
            path = search_queue.popleft()
            curr = path[len(path) - 1]

            if not curr in searched:
                searched.append(curr)
                for neighbor in graph[curr]:
                    if neighbor not in graph:
                        graph[neighbor] = []
                    if neighbor in path: return True
                    new_path = path + [neighbor]
                    search_queue.append(new_path)
    return False 

# Part 4: ISCONNECTED
def isConnected(graph:dict) -> bool:
    """ Checks if a given graph is connected

        :param graph: (dict) Graph to search through
        :return: (bool) True if the graph is connected, false otherwise

        >>> graph = {}
        >>> graph["you"] = ["bob"]
        >>> graph["bob"] = ["peggy"]
        >>> isConnected(graph)
        True
        >>> graph = {}
        >>> graph["you"] = ["bob"]
        >>> graph["peggy"] = ["alice"]
        >>> isConnected(graph)
        False
    """
    if not graph: return True
    start_node = list(graph.keys())[0]
    search_queue = deque()
    search_queue.append(start_node)
    searched = []
    while search_queue:
        curr = search_queue.popleft()
        if not curr in searched:
            searched.append(curr)
            for neighbor in graph[curr]:
                if neighbor not in graph:
                    graph[neighbor] = []
                search_queue.append(neighbor)
    return len(searched) == len(graph)

# Part 5: TOPOSORT
def topo(graph:dict, searched:list, node:str, order:deque) -> None:
    """ recursively orders a group of nodes in topological order, starting at a given node. 
        Edits a queue to be in the correct order. To be called by topoSort.

        :param graph: (dict) Graph to search through
        :param searched: (list) List of searched nodes
        :param node: (str) Node to start at each time.
        :param order: (deque) Graph to search through

        :return: None

        >>> graph = {}
        >>> graph["you"] = ["bob"]
        >>> graph["bob"] = ["peggy"]
        >>> searched = []
        >>> order = deque()
        >>> topo(graph, searched, "you", order)
        None
        >>> list(order)
        ['you', 'bob', 'peggy']
    """
    searched.append(node)
    for n in graph[node]:
        if n not in graph:
            graph[n] = []
        if not n in searched:
            topo(graph, searched, n, order)
    order.appendleft(node)

def topoSort(graph:dict) -> list:
    """ Orders a graph in topological order. Calls topo.

        :param graph: (dict) Graph to order topologically

        :return: (list) list of the nodes of graph in topological order
        >>> tinyDAG = {}
        >>> tinyDAG["a"] = ["b", "c"]
        >>> tinyDAG["b"] = ["d"]
        >>> tinyDAG["c"] = ["d"]
        >>> topoSort(tinyDAG)
        ['a', 'c', 'b', 'd']
    """
    if graph is None: return False
    searched = []
    order = deque()
    for node in list(graph.keys()):
        if not node in searched:
            topo(graph, searched, node, order)
    return list(order)
