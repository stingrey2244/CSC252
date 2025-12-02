# Name:  - Rey Snyder <br>
# Peers:  - Buddy Luong <br>
# References:  - N/A <br>

### DO NOT EDIT ###
def new_array(size: int):
    L = [0] * size
    return L

def printGrid(grid:list) -> None:
    for i in grid:
        for j in i:
            print(j, end=" ")
        print()
### END OF DO NOT EDIT BLOCK ###


# Problem 1: SQUARES
def check_area(grid, i:int, j:int) -> int:
    """ Recursively finds the size of a cluster of white("w") characters surrounding a given cell.
    :param grid: (list) 2D list (treated as array) representing the grid of characters(strings?)
    :param i: (int) row index
    :param j: (int) column index
    :return: (int) size of the cluster

    >>> check_area([["w", "w"], ["b", "w"]], 0, 0)
    3
    """
    height = len(grid)
    width = len(grid[0])
    if not (0 <= i < height and 0 <= j < width):
        return 0
    if grid[i][j] != 'w':
        return 0
    area = 1
    grid[i][j] = '*'  
    area += check_area(grid, i - 1, j)
    area += check_area(grid, i + 1, j)
    area += check_area(grid, i, j - 1)
    area += check_area(grid, i, j + 1)

    return area

def squares(grid:list) -> None:
    """ finds and prints the size of all clusters of "w" in the grid + total num of clusters
    :param grid: (list) 2D list (treated as array) representing the grid of characters

    >>> squares([["w", "w"], ["b", "w"]])
    Found a cluster of size 3
    1 total clusters found
    """
    if len(grid) == 0:
        return
    count = 0
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            num = check_area(grid, i, j)
            if num > 0:
                count += 1
                print("Found a cluster of size ", num)
    print(count, " total clusters found")
    return
            

# Problem 2: INVERSIONS
def slice (arr: list) -> list:
    """ splits a list into 2 parts (middle value is length//2 and the left side does NOT include mid).
    :param arr: (list) list to split
    :return: (list) A list containing two lists (left and right halves)

    >>> slice([1, 2, 3, 4])
    [[1, 2], [3, 4]]
    """
    mid = len(arr) // 2
    left = [None] * (mid)
    right = [None] * (len(arr) - mid)
    for i in range(mid):
        left[i] = arr[i]
    for j in range(len(arr) - mid):
         right[j] = arr[mid + j]
    return [left, right]


def merge(arr1: list, arr2: list) -> list:
  """ merges two sorted lists and counts the number of inversions.
    :param arr1: (list) sorted list #1
    :param arr2: (list) sorted list #2
    :return: (list) [# of inversions, merged sorted list]

    >>> merge([1, 3], [2, 4])
    [1, [1, 2, 3, 4]]
    """
  index1 = 0
  index2 = 0
  merge_index = 0
  inversions = 0
  merged = [None] * (len(arr1) + len(arr2))
  while index1 < len(arr1) and index2 < len(arr2):
    if arr1[index1] <= arr2[index2]:
      merged[merge_index] = (arr1[index1])      
      index1 += 1
    else:
      merged[merge_index] = (arr2[index2])
      index2 += 1
      inversions += len(arr1) - index1
    merge_index += 1

  while index1 < len(arr1):
    merged[merge_index] = arr1[index1]
    index1 += 1
    merge_index += 1

  while index2 < len(arr2):
    merged[merge_index] = arr2[index2]
    index2 += 1
    merge_index += 1

  return [inversions, merged]
    
  
def count_inversions(arr:list) -> list:
    """ Counts the number of inversions in a list.
    :param arr: (list) List of integers
    :return: (list) [num of inversions, sorted list]

    >>> count_inversions([2, 3, 1])
    [2, [1, 2, 3]]
    """
    if len(arr) < 2:
        return [0, arr]
    lr = slice(arr)
    left = lr[0]
    right = lr[1]
    
    left_res = count_inversions(left)
    right_res = count_inversions(right)
    left_inversions = left_res[0]
    right_inversions = right_res[0]
    left_sorted = left_res[1]
    right_sorted = right_res[1]

    res = merge(left_sorted, right_sorted)
    combined_inversions = res[0]
    merged = res[1]

    total_inversions = left_inversions + right_inversions + combined_inversions
    return [total_inversions, merged]
  
def inversions(arr:list) -> None:
    """ Prints the number of inversions in a list.
    :param arr: (list) List of integers

    >>> inversions([1, 3, 2])
    There are 1 inversions in [1, 3, 2]
    """ 
    ans = count_inversions(arr)
    print("There are", ans[0], "inversions in", arr)


# Problem 3: POINTS

def bubble_sort(arr:list):
    """ Sorts a list of points based on their x-coordinates using bubble sort.
    :param arr: (list) List of points (tuples)
    :return: (list) Sorted list of points

    >>> bubble_sort([(2, 3), (1, 5)])
    [(1, 5), (2, 3)]
    """
    n = len(arr)
    for h in range(n - 1): 
        for i in range(n - 1):
            if arr[i][0] > arr[i + 1][0]:
                temp = arr[i]
                arr[i] = arr[i + 1]
                arr[i + 1] = temp
    return arr
def distance(p1: tuple, p2: tuple) -> float:
    """ calculates Euclidean distance between two points.
    :param p1: (tuple) first point (x, y)
    :param p2: (tuple) second point (x, y)
    :return: (float) Distance between the two points

    >>> distance((0, 0), (3, 4))
    5.0
    """
    return ((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2) ** 0.5

def closest_pair(points: list, low: int, high: int) -> list:
    """recursively finds the closest pair of points in a sorted list.
    :param points: (list) list of points (tuples), sorted by x values
    :param low: (int) start index in the list
    :param high: (int) end index (exclusive)
    :return: (list) [minimum distance, point1, point2]

    >>> closest_pair([(0, 0), (0, 1)], 0, 2)
    [1, (0, 0), (0, 1)]
    """
    n = high - low
    if (n <= 1):
        return [float("inf"), None, None]
    elif (n == 2):
        return [distance(points[low], points[low + 1]), points[low], points[low + 1]]
    else:
        mid = (low + high) // 2
        left = closest_pair(points, low, mid)
        right = closest_pair(points, mid, high)
        
        if left[0] < right[0]:
            dist = left[0]
            pair = [left[1], left[2]]
        else:
            dist = right[0]
            pair = [right[1], right[2]]
        
        mid_x = points[mid][0]
        strip = [0] * (high - low)
        strip_index = 0

        for i in range(low, high):
            x_diff = points[i][0] - mid_x
            if x_diff < 0:
                x_diff = -x_diff
            if x_diff < dist:
                strip[strip_index] = points[i]
                strip_index += 1

        for i in range(strip_index):
            for j in range(i + 1, strip_index):
                d = distance(strip[i], strip[j])
                if d < dist:
                    dist = d
                    pair[0] = strip[i]
                    pair[1] = strip[j]

    return [dist, pair[0], pair[1]]
        
def points(point_list: list) -> None:
    """ finds and prints the two closest points in a list.
    :param point_list: (list) list points/tuples (x, y) 

    >>> points([(-2, 0),(0, 0),(100, 100)])
    (-2, 0) and (0, 0) are the two closest points.
    """
    bubble_sort(point_list) 
    result = closest_pair(point_list, 0, len(point_list))
    if result[1] == None or  result[2] == None:
        print("None found")
        return
    print(result[1], "and", result[2], "are the two closest points.")

def main(): # Test your code here.
    example_grid = [["b","b","b","b","b","b","b","b","b","b"],
        ["b","w","b","b","w","w","b","w","w","b"],
        ["b","b","b","b","b","w","b","w","w","b"],
        ["b","w","w","w","b","b","w","w","w","b"],
        ["b","w","b","w","b","w","w","b","b","b"],
        ["b","w","b","w","w","w","b","w","b","b"],
        ["b","w","b","b","b","b","w","w","w","b"],
        ["b","w","b","w","b","b","w","w","w","b"],
        ["b","w","b","w","b","b","w","w","w","b"],
        ["b","b","b","b","b","b","b","b","b","b"]]
    printGrid(example_grid)
    squares(example_grid)
    
    example_array = [1,3,5,2,4,6]

    inversions(example_array)
    
    example_points = [(-2,2),(-2,0),(0,0),(1,1),(3,3),(4,0),(5,2)]
    points(example_points)

    #tests:
    print("_____________________")
    print("\nProblem 1:")
    print("_____________________")

    grid1 = [["w"]]
    print("Test 1: 1x1 grid (white)")
    printGrid(grid1)
    squares(grid1)  #expected: 1
    print("_____________________")

    grid2 = [["b"]]
    print("Test 2: 1x1 grid (black)")
    printGrid(grid2)
    squares(grid2)  #expected: nothing/no output
    print("_____________________")


    grid3 = [["w", "w"], ["b", "w"]]
    print("\nTest 3: one cluster")
    printGrid(grid3)
    squares(grid3)  #expected: cluster of 3
    print("_____________________")

    grid4 = []
    print("\nTest 4: Empty grid")
    squares(grid4)  #expected: no output
    print("_____________________")

    grid5 = [
        ["w", "b", "w"],
        ["b", "b", "b"],
        ["w", "w", "b"]
    ]
    print("\nTest 5: multiple clusters")
    printGrid(grid5)
    squares(grid5)  
    #expected: clusters of size 1, 1, and 2
    print("_____________________")

    print("\nProblem 2:")
    print("_____________________")

    print("\nTest 6: Empty list")
    inversions([])  #expected: 0 inversions
    print("_____________________")

    print("\nTest 7: one element")
    inversions([42])  #expected: 0 inversions
    print("_____________________")

    print("\nTest 8: 2 elements (sorted)")
    inversions([1, 2])  #expected: 0 inversions
    print("_____________________")

    print("\nTest 9: 2 elements (reversed)")
    inversions([2, 1])  #expected: 1 inversion
    print("_____________________")

    print("\nTest 10: list")
    inversions([1, 3, 5, 2, 4, 6])  #expected: 3 inversions
    print("_____________________")

    print("\nTest 11: sorted list")
    inversions([1, 2, 3, 4, 5])  #expected: 0 inversions
    print("_____________________")

    print("\nTest 12: reverse sorted list")
    inversions([5, 4, 3, 2, 1])  #expected: 10 inversions
    print("_____________________")

    print("\nProblem 3:")
    print("_____________________")


    print("\nTest 13: empty list")
    points([])  #expected: none found
    print("_____________________")

    print("\nTest 14: 1 point")
    points([(0, 0)])  #expected: none found
    print("_____________________")

    print("\nTest 15: 2 points")
    points([(0, 0), (3, 4)])  #expected: (0, 0) and (3, 4) are the closest
    print("_____________________")

    print("\nTest 16: Multiple points with unique closest pair")
    points([(0, 0), (1, 1), (5, 5), (10, 10)])  
    #expected: (0, 0) and (1, 1) are closets
    print("_____________________")

    print("\nTest 17: tie for closest")
    points([(0, 0), (0, 2), (3, 0), (3, 2)])  
    # Expected: ?? either (0, 0) and (0, 2) OR (3, 0), (3, 2)
    # Note: My function only prints ONE of the pairs if there is a tie,
    # it wasn't specified in the assignment what to do in the case of a tie, so 
    # I decided just to only print one pair
    print("_____________________")

    print("\nTest 18: same x")
    points([(2, 0), (2, 2), (2, 3), (2, 5)])  
    #expected: (2, 2) and (2, 3) are closest
    print("_____________________")

    print("\nTest 20: same y")
    points([(0, 4), (2, 4), (3, 4), (5, 4)])  
    #expected: (0, 4) and (2, 4) are the closest
    print("_____________________")

if __name__ == "__main__":
    main()


