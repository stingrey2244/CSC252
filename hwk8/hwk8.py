#Name:       - your name
#Peers:      - names of CSC252 students who you consulted or "N/A"
#References: - URL of resources used or "N/A"

def get_initial_parents(graph:dict, initial:str) -> dict:
    parents = {}
    for node in graph.keys():
        if node != None and node != initial:
            parents[node] = None
    initial_neighbors = graph[initial]
    if initial_neighbors == None:   # Error Checking
        return None
    for key in initial_neighbors.keys():
        parents[key] = initial
    return parents
    
def get_initial_costs(graph:dict, initial:str) -> dict:
    costs = {}
    for node in graph.keys():
        if node != None and node != initial:
            costs[node] = float("inf")
    initial_neighbors = graph[initial]
    if initial_neighbors == None:   # Error Checking
        return None
    for key, value in initial_neighbors.items():
        costs[key] = value
    return costs

def find_lowest_cost_node(costs:dict, processed:list) -> str:
    lowest_cost = float("inf")
    lowest_cost_node = None
    # Go through each node.
    for node in costs:
        cost = costs[node]
        # If it's the lowest cost so far and hasn't been processed yet...
        if cost < lowest_cost and node not in processed:
            # ... set it as the new lowest-cost node.
            lowest_cost = cost
            lowest_cost_node = node
    return lowest_cost_node

def run_dijkstra(graph:dict, start:str, finish:str) -> list:
    processed = [] 
    parents = get_initial_parents(graph, start)
    costs = get_initial_costs(graph, start)
    node = find_lowest_cost_node(costs,processed)

    while node is not None:     
        cost = costs[node]
        neighbors = graph[node] 
        for n in neighbors.keys():
            new_cost = cost + neighbors[n]
            if costs[n] > new_cost:
                costs[n] = new_cost 
                parents[n] = node
        processed.append(node)
        node = find_lowest_cost_node(costs,processed)

    path = [finish] 
    node = finish
    while (node != start):
        if parents[node] != None:
            node = parents[node]
            path = [node] + path
    return path


def getGraph() -> dict:
# the graph
    graph = {}

    graph["ford"] = {}
    graph["ford"]["hubbard"] = 1

    graph["tyler"] = {}
    graph["tyler"]["hubbard"] = 4
    graph["tyler"]["haven/wesley"] = 5

    graph["haven/wesley"] = {}
    graph["haven/wesley"]["ziskind"] = 1
    graph["haven/wesley"]["hopkins"] = 2
    graph["haven/wesley"]["tyler"] = 5

    graph["hubbard"] = {}
    graph["hubbard"]["tyler"] = 4

    graph["ziskind"] = {}
    graph["ziskind"]["haven/wesley"] = 1
    graph["ziskind"]["northrop"] = 0
    graph["ziskind"]["capen"] = 0
    graph["ziskind"]["park"] = 3

    graph["northrop"] = {}
    graph["northrop"]["ziskind"] = 0
    graph["northrop"]["chase"] = 1
    graph["northrop"]["albright"] = 3
    graph["northrop"]["capen"] = 0

    graph["chase"] = {}
    graph["chase"]["northrop"] = 1

    graph["albright"] = {}
    graph["albright"]["northrop"] = 3

    graph["capen"] = {}
    graph["capen"]["ziskind"] = 0
    graph["capen"]["northrop"] = 0

    graph["park"] = {}
    graph["park"]["ziskind"] = 3
    graph["park"]["tenney"] = 1

    graph["hopkins"] = {}
    graph["hopkins"]["haven/wesley"] = 2

    graph["king"] = {}
    graph["king"]["tenney"] = 2
    graph["king"]["wilson"] = 1

    graph["emerson"] = {}
    graph["emerson"]["tenney"] = 1

    graph["wilson"] = {}
    graph["wilson"]["haynes"] = 0
    graph["wilson"]["king"] = 1

    graph["haynes"] = {}
    graph["haynes"]["wilson"] = 0

    graph["tenney"] = {}
    graph["tenney"]["park"] = 1
    graph["tenney"]["king"] = 2
    graph["tenney"]["emerson"] = 1

    return graph

def main():           
    graph = getGraph()
    print(graph)
    nodes = [key for key in graph.keys()]
    start = 'ford'
    print(f"Start node is {start}\n")
    print("Pick End Node: (enter 1..{len(nodes)})")
    for i, node in enumerate(nodes):
        print(f"{i + 1}. {node}")
    end_index = int(input())
    end = nodes[end_index - 1]
    print(f"End node is {end}\n")
    print(f"Running Dijkstra's on path from {start} to {end}...")
    path = run_dijkstra(graph, start, end)
    print("The shortest path is", path)
    weight = 0
    if len(path) == 0:
        print("No Path Found")
    elif len(path) == 1:
        print("Weight is 0")
    else:
        curr = path[0]
        next = path[1]
        for i in range(2, len(path)):
            weight += int(graph[curr][next])
            curr = next
            next = path[i]
        weight += int(graph[curr][next])
        print("Weight is", weight)

if __name__ == "__main__":
    main()