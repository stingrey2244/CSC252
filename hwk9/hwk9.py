# Name:       - Rey Snyder
# Peers:      - N/A
# References: - N/A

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
            if neighbor not in new_graph[node]:
                new_graph[node].append(neighbor)
            if neighbor not in new_graph:
                new_graph[neighbor] = []

            if not node in new_graph[neighbor]:
                new_graph[neighbor].append(node)
    return new_graph
 
def append(A:list, value) -> list:
    """ Appends a value to the end of an array.

        :param A: (list) Array to append to
        :param value: Value to append
        :return: (list) A new array with value appended to the end

        >>> A = [1, 2, 3]
        >>> append(A, 4)
        [1, 2, 3, 4]
    """
    if A is None:
        A = []
    new_array = [None] * (len(A) + 1)
    for i in range(len(A)):
        new_array[i] = A[i]
    new_array[len(A)] = value
    return new_array


def combine(A:list, B:list) -> list:
    """ Combines 2 arrays into one array (appends the second to the first).

        :param A: (list) First array
        :param B: (list) Second array
        :return: (list) A new array (B is appended to A)

        >>> A = [1, 2, 3]
        >>> B = [4, 5, 6]
        >>> combine(A, B)
        [1, 2, 3, 4, 5, 6]
    """
    if A is None: A = []
    if B is None: B = []
    countA = 0
    for i in range(len(A)):
        if A[i] is not None:
            countA += 1

    countB = 0
    for i in range(len(B)):
        if B[i] is not None:
            countB += 1

    C = [0] * (countA + countB)
    index = 0 
       
    for i in range(len(A)):
        if A[i] is not None:
            C[index] = A[i] 
            index += 1
    for i in range(len(B)):
        if B[i] is not None:
            C[index] = B[i]
            index+=1
    return C

def split(arr:list, start:int, end:int):
    """ Creates a sub-array of a given array from indices [start, end).

        :param listTree: (list) Array to split
        :param start: (int) Starting index (included in final)
        :param end: (int) Ending index (excluded from final)
        :return: (list) A new array (indices  [start, end))

        >>> A = [1, 2, 3, 4, 5, 6]
        >>> split(A, 1, 5)
        [2, 3, 4, 5]
    """
    size = end - start
    new_arr = [None] * size
    j = 0
    for i in range(start, end):
        new_arr[j] = arr[i]
        j += 1
    return new_arr

def remove(A:list, index:int) -> list:
    """ removes a value from an array at a specified index

        :param A: (list) Array to remove from
        :param index(int): index to remove
        :return: (list) A new array with value at index removed

        >>> A = [1, 2, 3, 4, 5]
        >>> remove(A, 2)
        [1, 2, 4, 5]
    """
    if A is None:
        A = []
    if index < 0 or index >= len(A):
        return A
    new_array = [None] * (len(A) - 1)
    for i in range(index):
        new_array[i] = A[i]
    if index < len(A):
        for i in range(index, len(A) -1):
            new_array[i] = A[i + 1]
    return new_array

def valid_color(graph:dict, state_colors:dict, state:str, color:str) -> bool:
    """
    Check whether a given color can be assigned to a state without allowing neighbors to have the 
    same color.
    :param graph: (dict) graph with adjacency info
    :param state_colors: (dict) assigned colors
    :param state: (str) state to compare
    :param color: (str) potential color for state
    :return: (bool) True if color is a valid color for state

    >>> g = {}
    >>> s = {}
    >>> g["Alabama"] = ["Alaska"]
    >>> g["Alaska"] = ["Alabama"]
    >>> s["Alabama"] = ["Blue"]
    >>> valid_color(g, s, "Alaska", "Blue")
    False
    >>> valid_color(g, s, "Alaska", "Red")
    True
    """
    available = True #is this current color available?
    if len(graph[state]) > 0:
        for neighbor in graph[state]:
            if state_colors[neighbor] == color:
                available = False
    return available

def merge(arr1: list, arr2: list, graph:dict) -> list:
  """ Merges two sorted lists.
    :param arr1: (list) Sorted list #1
    :param arr2: (list) Sorted list #2
    :param graph: (dict) graph ot use to compare edge count
    :return: (list) Merged sorted list

    >>> g = {}
    >>> g["Alabama"] = []
    >>> g["Alaska"] = ["Alabama"]
    >>> g["California"] = ["Alaska", "Alabama"]
    >>> merge(["Alabama", "Alaska"], ["California"], g)
    ["California", "Alaska", "Alabama"]
    """
  index1 = 0
  index2 = 0
  merge_index = 0
  merged = [None] * (len(arr1) + len(arr2))
  while index1 < len(arr1) and index2 < len(arr2):
    if len(graph[arr1[index1]]) <= len(graph[arr2[index2]]):
      merged[merge_index] = (arr1[index1])      
      index1 += 1
    else:
      merged[merge_index] = (arr2[index2])
      index2 += 1
    merge_index += 1

  while index1 < len(arr1):
    merged[merge_index] = arr1[index1]
    index1 += 1
    merge_index += 1

  while index2 < len(arr2):
    merged[merge_index] = arr2[index2]
    index2 += 1
    merge_index += 1

  return merged

def merge_sort(arr: list, graph:dict) -> list:
    """ Sorts a list (merge_sort algorithm) based on how many neighbors each state has/
    :param arr: (list) List to sort
    :param graph: (dict) graph to use to rank states
    :return: (list) sorted list

    >>> g = {}
    >>> g["Alabama"] = []
    >>> g["Alaska"] = ["Alabama"]
    >>> g["California"] = ["Alaska", "Alabama"]
    >>> merge_sort(["Alabama", "Alaska", "California"], g)
    ["California", "Alaska", "Alabama"]
    """
    n = len(arr)
    if n < 2:
        return arr

    mid = n // 2
    left = split(arr, 0, mid)
    right = split(arr, mid, n)

    left = merge_sort(left, graph)
    right = merge_sort(right, graph)
    return merge(left, right, graph)

def map_color1(graph:dict, color_list:list) -> list:
    """
    Colors a map (in graph form) by picking the state with the next most neighbors, assigning the first used color
    if possible, or a new color it not, continues until all states are colored.

    :param graph: (dict) graph of states and their neighboring states
    :param color_list: (list) kist of possible colors
    :return: (list) [state_colors, colors] where colors is used colors, and state_colors is a dict of color assignments
    
    >>> g = {}
    >>> g["Alabama"] = []
    >>> g["Alaska"] = ["Alabama"]
    >>> g["California"] = ["Alaska", "Alabama"]
    >>> c = ["Blue", "Green", "Yellow"]
    >>> map_color2(g, c)
    [{Alabama: "Green", Alaska: "Yellow, California: "Blue"}, ["Blue", "Green", "Yellow"]]
    """
    states = list(graph.keys())
    states = merge_sort(states, graph)
    if color_list is None or len(color_list) < 1 or graph is None:
        return {}
    colors = [] #colors that have been used
    state_colors = {state: -1 for state in graph} #each state's assignment
    for state in states:
        #look through available colors <- can we color this state with this color?
        set_color = False #have we set the color?
        if len(color_list) > 0:
            for color in colors:
                if valid_color(graph, state_colors, state, color):
                        set_color = True
                        state_colors[state] = color
                        break
        if not set_color:
            i = len(colors)
            if len(color_list) <= i:
                return {} #not possible to color graph with given color list :(
            state_colors[state] = color_list[i]
            colors = append(colors, color_list[i])
    return [state_colors, colors]

def map_color2(graph:dict, color_list:list) -> list:
    """
    Colors a map (in graph form) by picking a color, assigning it to all possible states, and then moving
    on to the next color until all states are colored.

    :param graph: (dict) graph of states and their neighboring states
    :param color_list: (list) kist of possible colors
    :return: (list) [state_colors, colors] where colors is used colors, and state_colors is a dict of color assignments

    >>> g = {}
    >>> g["Alabama"] = []
    >>> g["Alaska"] = ["Alabama"]
    >>> g["California"] = ["Alaska", "Alabama"]
    >>> c = ["Blue", "Green", "Yellow"]
    >>> map_color2(g, c)
    [{Alabama: "Green", Alaska: "Yellow, California: "Blue"}, ["Blue", "Green", "Yellow"]]
    """
    #pick a color, add it to colors, go through each state in states_left,
    # if it can be colored that color, color it that color. Keep going until we run out of colors 
    # or all the states have been assigned a color
    if color_list is None or len(color_list) < 1 or graph is None:
        return {}
    colors = [] #used colors
    state_colors = {state: -1 for state in graph} #each state's assignment
    index = 0
    states_left = len(graph)
    while(states_left > 0 and len(colors) < len(color_list)):
        curr = color_list[index]
        colors = append(colors, curr)
        for state in graph:
            if state_colors[state] == -1:
                if valid_color(graph, state_colors, state, curr):
                    state_colors[state] = curr
                    states_left -= 1
        index += 1
    return [state_colors, colors]

def main():
    f = open('color-US-states.csv')
    states = []
    lines = f.readlines()
    for i, line in enumerate(lines):
        if i == 0:
            continue
        line = line.strip()
        line = line.replace("\"", "")
        line = line.replace(", ", ",")
        line = line.split(',')
        states = append(states, line)
    f.close()

    graph = {}
    for state in states:
        graph[state[0]] = split(state, 1, len(state) - 1)
        if graph[state[0]] == ['']: graph[state[0]] = []
    graph = convertDAGToUG(graph)

    color_list = ["Red","Orange","Yellow","Green","Blue","Purple","Pink","Brown","Black","White","Gray","Cyan","Magenta","Lime","Teal","Lavender","Beige","Maroon","Olive","Navy"]

    print(f"Pick Map Coloring Strategy! Enter \"1\" for function 1 and \"2\" for function 2")
    choice = int(input())
    if choice == 1:
        print(f"Running function 1!")
        a = map_color1(graph, color_list)
        m = a[0]
        num = len(a[1])
        print(f"The map was colored in {num} colors!")
        print(f"The state assignments are:")
        for state in m:
            print(f"{state}: {m[state]}")
    elif choice == 2:
        print(f"Running function 2!")
        a = map_color2(graph, color_list)
        m = a[0]
        num = len(a[1])
        print(f"The map was colored in {num} colors!")
        print(f"The state assignments are:")
        for state in m:
            print(f"{state}: {m[state]}")
    else:
        print(f"Invalid Choice!")
        exit()


if __name__ == "__main__":
    main()