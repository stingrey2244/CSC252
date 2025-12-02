# Name:  - Rey Snyder <br>
# Peers:  - N/A <br>
# References:  
# - https://www.geeksforgeeks.org/dsa/convex-hull-using-graham-scan/ <br>
# - https://www.geeksforgeeks.org/dsa/convex-hull-algorithm/ <br>
# - https://www.geeksforgeeks.org/dsa/implement-stack-using-array/ <br>
# - https://people.computing.clemson.edu/~goddard/texts/algor/A1.pdf <br? 


class Point:
    """ Point class for storing (x,y) coordinates.

    >>> myPoint = Point(7, 8)
    >>> print(myPoint)
    (7, 8)
    """
    def __init__(self, x, y):
        """ Constructor of new point with a x and y. 
        :param x: (int) x value of point
        :param y: (int) y value of point
        :return : (Point) a pointer to the object
        """
        self.x = x
        self.y = y

    def __eq__(self, comparison) -> bool:
        """ Compares if given point is equal to self(same x and same y). 
        :param comparison: (Point) Point to compare
        :return : (bool) true if points are equal

         >>> A = Point(7, 8)
         >>> B = Point(7, 8)
         >>> A == B
         True
        """
        return ((self.x == comparison.x) and (self.y == comparison.y))
    
    def __str__(self) -> str:
         """ Converts point to string
        :return : (str) (x,y) coords of point in string form.

         >>> A = Point(7, 8)
         >>> print(A)
        (7, 8)
        """       
         return f"({self.x}, {self.y})"

def orientation(p0:Point, p1:Point, p2:Point) -> int:
    """ Determines if (p0 -> p1 -> p2) are clockwise, counterclockwise, or collinear. 
        Uses the dot product to find the angle θ between (p0 -> p1) and (p0 -> p2).

        :param p0: (Point) Anchor point
        :param p1: (Point) Mid point
        :param p1: (Point) End point

        :return : (int) -1 if clockwise, 1 if counter-clockwise, 0 if collinear

         >>> A = Point(0, 0)
         >>> B = Point(1, 0)
         >>> c = Point(1, 1)
         >>> orientation(A, B, C
            1
    """
    Ax = p1.x - p0.x
    Ay = p1.y - p0.y
    Bx = p2.x - p0.x
    By = p2.y - p0.y 
    # vector A = (Ax, Ay) -> from p0 to p1
    # vector B = (Bx, By) -> from p0 to p2 
    dot_product = ((Ax * By) - (Ay * Bx)) #math rules!
    if dot_product < 0:
        return -1 #clockwise
    elif dot_product > 0:
        return 1 #counter-clockwise
    else: 
        return 0 #collinear

def distSq(p0:Point, p1:Point) -> int:
     """ Returns the distance squared between two 2D points. 
        Note that this is useful in comparing absolute distances where one might be negative.

        :param p0: (Point) Initial point
        :param p1: (Point) Second point

        :return : (int) distance squared between p0 and p1

         >>> A = Point(0, 0)
         >>> B = Point(2, 0)
         >>> distSq(A, B)
            4
    """
     return (p1.x - p0.x)**2 + (p1.y - p0.y)**2

    
def compare(p1: Point, p2: Point, p0: Point) -> int:
    """ Comparison function for two points. Compares polar angles relative to p0 of two points. 
        p0 polar angle first, then smaller polar angles, for collinear points closer points come first.

        :param p1: (Point) First point to compare
        :param p2: (Point) Second point to compare
        :param p0: (Point) Anchor/reference point

        :return : (int) -1 for p1 > p2 1 for p1 < p2 

         >>> A = Point(2, 2)
         >>> B = Point(2, 0)
         >>> C = Point(0, 0)
         >>> compare(A, B, C)
            -1
    """
    o = orientation(p0, p1, p2)
    if p0 == p1: return -1 #ensures anchor point is first :)
    if p0 == p2: return 1
    if o == 0:
        d = distSq(p0, p1) - distSq(p0, p2)
        if d == 0:
            return 0
        return -1 if d < 0 else 1
    return -1 if o > 0 else 1 #p1 < p2

def merge(left: list, right:list, p0:Point) -> list:
    """ Standard merge function, altered to compare using above specified compare() function. 
        To be called by merge_sort()

        :param left: (list) Left half of list to merge
        :param right: (list) Right half of list to merge
        :param p0: (Point) Anchor/reference point

        :return : (list) merged list ordered by polar angle

         >>> p0 = Point(0,0)
         >>> p1 = Point(4,0)
         >>> p2 = Point(0,3)
         >>> p3 = Point(1,1)
         >>> p4 = Point(-1,7)
         >>> left = [p1, p2]
         >>> right = [p3, p4]
         >>> merged = merge(left, right, p0)
         >>> for point in merged: print(point)
            (4, 0)
            (1, 1)
            (0, 3)
            (-1, 7)
            
    """
    i = 0 #index into left
    j = 0 #index into right
    k = 0 #index into merged
    merged = [None] * (len(left) + len(right))
    while i < len(left) and j < len(right):
        if compare(left[i], right[j], p0) == -1:
            merged[k] = left[i]
            i += 1
        else:
            merged[k] = right[j]
            j += 1
        k += 1
    while i < len(left):
        merged[k] = left[i]
        i += 1
        k += 1
    while j < len(right):
        merged[k] = right[j]
        j += 1
        k += 1
    return merged

def merge_sort(points: list, p0: Point) -> list:
    """ Merge_sort implementation, recursively splits list in 2, calls merge_sort on each half, 
        and then merges two halves back together.

        :param points: (list) List to sort
        :param p0: (Point) Anchor/reference point

        :return : (list) Sorted list, in order by polar angle in reference to p0.

         >>> p0 = Point(0,0)
         >>> p1 = Point(4,0)
         >>> p2 = Point(0,3)
         >>> p3 = Point(1,1)
         >>> p4 = Point(-1,7)
         >>> list = [p1, p2, p3, p4]
         >>> sorted = merge_sort(list, p0)
         >>> for point in sorted: print(point)
            (4, 0)
            (1, 1)
            (0, 3)
            (-1, 7)
    """
    n = len(points)
    if n < 2:
        return points
    mid = n//2
    left = [None] * mid
    right = [None] * (n - mid)

    for i in range(mid):
        left[i] = points[i]
    for j in range(n - mid):
        right[j] = points[mid + j]

    sorted_left = merge_sort(left, p0)
    sorted_right = merge_sort(right, p0)
    return merge(sorted_left, sorted_right, p0)

def convexHull(points: list) -> list:
    """ Given a list of (x,y) pairs, uses the Graham Scan algorithm to determine the convex hull
        (the smallest convex polygon that contains all of the points).

        :param points: (list) List of tuples to find the convex hull of.

        :return : (list) list of points that make up the convex hull.

         >>> points = [[0, 0], [1, -4], [-1, -5], [-5, -3], [-3, -1],
            [-1, -3], [-2, -2], [-1, -1], [-2, -1], [-1, 1]]
         >>> hull = convexHull(points)
         (-1, -5)
         (1, -4)
         (0, 0)
         (-3, -1)
         (-5, -3)
    """
    if points is None: return None
    n = len(points)
    A = [None] * n
    for i in range(n):
        A[i] = Point(points[i][0], points[i][1])
    if n < 3: 
        return [[-1]]
    
    min_index = 0
    #find the lowest point (leftmost if there is a tie)
    for i in range(len(A)):
        if A[i].y < A[min_index].y or (A[i].y == A[min_index].y and A[i].x < A[min_index].x):
           min_index = i
    #putting min point first
    temp = A[0]
    A[0] = A[min_index]
    A[min_index] = temp
    p0 = A[0]

    sorted = merge_sort(A, p0)
     # remove collinear points

    m = 1
    for i in range(1, len(sorted)):
        while i < len(sorted) - 1 and orientation(p0, sorted[i], sorted[i+1]) == 0:
            i += 1
        sorted[m] = sorted[i]
        m +=1

    if m < 3:
        return [[-1]]

    #phase 2:
    stack = [None] * m
    top = 1
    stack[0] = sorted[0]
    stack[1] = sorted[1]

    for i in range(2, m):
        while top >= 1 and orientation(stack[top - 1], stack[top], sorted[i]) < 1:
            top -= 1
        top += 1
        stack[top] = sorted[i]

    if top < 2:
        return [[-1]]
    
    final = [None] * (top + 1)
    for i in range(top + 1):
        final[i] = stack[i]
    return final

if __name__ == "__main__":
    ex0 = [[1,0],[4,0],[7,0],[6,3],[4,3],[1,4],[2,6],[6,6]]
    example_points = [[0, 0], [1, -4], [-1, -5], [-5, -3], [-3, -1],
        [-1, -3], [-2, -2], [-1, -1], [-2, -1], [-1, 1]]
    two_points = [[0, 0], [1, -4]]
    three_points = [[0, 0], [1, -4], [-2, -1]]
    collinear_points = [[0, 0], [1, 1], [2, 2], [3,3]]
    points_some_collinear= [[0, 0], [1, -4], [-1, -5], [-5, -3], [-3, -1],
        [-1, -3], [-2, -2], [-1, -1], [-2, -1], [-1, 1], [-4,2], [.5,-2]]
    ex2_points = [[0,3], [2,2], [1,1], [2,1], [3,0], [0,0], [3,3]]
    already_hull = [[0,0], [0,1], [1,0], [1,1]]
    ex3_points = [[0,0], [2,0], [1,1], [1,0.5]]
    ex4_points = [[0,0], [1,2], [2,1], [2,2], [3,0]]
    ex5_points = [[0, 0], [2, 0], [4, 0],[4, 2], [2, 4], [0, 4],[1, 2], [2, 2], [3, 2]]
    ex6_points = [[0, 0],[2, 2], [4, 4],[-2, 2], [-4, 4],[2, -2], [4, -4],[-2, -2], [-4, -4]]
    ex7_points = [[0, 0], [1, 3], [2, 1], [3, 4], [4, 2], [5, 5], [6, 0], [3, 2]]
    tests = [ex0, example_points, two_points, three_points, collinear_points, ex2_points,
              already_hull, ex3_points, ex4_points, ex5_points, ex6_points, ex7_points]
    for i, test in enumerate(tests):

        print(f"Test {i}:")
        print(f"Input: {test}" )
        print(f"Output: " )
        hull = convexHull(test)
        if len(hull) == 1:
            print(hull)
        else:
            for point in hull:
                print(point)
        print("_____________________")