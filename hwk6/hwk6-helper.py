# Name:  - Rey Snyder <br>
# Peers:  - N/A <br>
# References:  - N/A <br>
from hwk6 import *

def getSmallDirectedExample() -> dict:
    graph = {}
    graph["you"] = ["alice", "bob"]
    graph["bob"] = ["peggy"]
    graph["alice"] = ["claire"]
    graph["claire"] = ["tom", "jonny"]
    graph["peggy"] = []
    graph["tom"] = []
    graph["jonny"] = []
    return graph

def main():
    POL_helper()    #Test is hwk6.py imported correctly.
    dag_graph = getSmallDirectedExample()
    empty_graph = {}
    one_node = {}
    one_node["tom"] = []
    unconnected = {}
    unconnected["you"] = ["alice", "bob"]
    unconnected["bob"] = ["alice"]
    unconnected["claire"] = ["tom", "jonny"]
    unconnected["tom"] = []
    unconnected["jonny"] = []
    tinyDAG = {}
    tinyDAG["a"] = ["b", "c"]
    tinyDAG["b"] = ["d"]
    tinyDAG["c"] = ["d"]

    print("_____________________")
    print("\nProblem 1 (DAG2UG):")
    print("_____________________")
    print("Test 0: graph is None")
    print(convertDAGToUG(None))
    print("_____________________")
    print("Test 1: Empty Graph")
    print(convertDAGToUG(empty_graph)) #expected {}
    print("_____________________")
    print("Test 2: One Node")
    print(convertDAGToUG(one_node)) #expected {'tom': []}
    print("_____________________")
    print("Test 3: multiple elements")
    print(convertDAGToUG(dag_graph)) 
    print("_____________________")
    print("Test 4: unconnected graph")
    print(convertDAGToUG(unconnected)) 
    print("_____________________")
    print("\nProblem 2 (BFS):")
    print("_____________________")
    print("Test 5: empty graph")
    print(findBFSPath(empty_graph, "A", "B")) 
    print("_____________________")
    print("Test 6: Nodes Don't exist")
    print(findBFSPath(dag_graph, "A", "B")) 
    print("_____________________")
    print("Test 7: Regular case(dag_graph)")
    print(findBFSPath(dag_graph, "you", "tom")) 
    print("_____________________")
    print("Test 8: No Path")
    print(findBFSPath(unconnected, "you", "tom")) 
    print("_____________________")
    print("Test 9: BFS to self (you -> you)")
    print(findBFSPath(dag_graph, "you", "you")) 
    print("_____________________")
    print("Test 10: Graph is None")
    print(findBFSPath(None, "you", "you")) 
    print("_____________________")
    print("\nProblem 3 (ISCYCLIC):")
    print("_____________________")
    print("Test 11: graph is empty")
    print(isCyclic({})) 
    print("_____________________")
    print("Test 12: graph is None")
    print(isCyclic(None)) 
    print("_____________________")
    print("Test 13: No cycles, dag graph")
    print(isCyclic(dag_graph)) 
    print("_____________________")
    print("Test 14: Yes cycles")
    print(isCyclic(convertDAGToUG(dag_graph))) 
    print("_____________________")
    print("Test 15: One Node")
    print(isCyclic(one_node))
    print("_____________________")
    print("\nProblem 4 (ISCONNECTED):")
    print("_____________________")
    print("Test 16: One Node")
    print(isConnected(one_node))
    print("_____________________")
    print("Test 17: Empty Graph")
    print(isConnected({}))
    print("_____________________")
    print("Test 18: Graph is None")
    print(isConnected(None))
    print("_____________________")
    print("Test 19: Connected Graph")
    print(isConnected(convertDAGToUG(dag_graph)))
    print("_____________________")
    print("Test 20: Disconnected Graph")
    print(isConnected(unconnected))
    print("_____________________")
    print("\nProblem 5 (TOPOSORT):")
    print("_____________________")
    print("Test 21: Empty Graph")
    print(topoSort(empty_graph))
    print("_____________________")
    print("Test 22: One Node Graph")
    print(topoSort(one_node))
    print("_____________________")
    print("Test 23: Connected Graph")
    print(topoSort(dag_graph))
    print("_____________________")
    print("Test 24: Uconnected Graph")
    print(topoSort(unconnected))
    print("_____________________")
    print("Test 25:")
    print(topoSort(tinyDAG))
    print("_____________________")
if __name__ == "__main__":
    main()