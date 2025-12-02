# Name:  - Rey Snyder <br>
# Peers:  - N/A <br>
# References:  - N/A <br>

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
        return []
    new_array = [None] * (len(A) + 1)
    for i in range(len(A)):
        new_array[i] = A[i]
    new_array[len(A)] = value
    return new_array

def pop(A:list) -> list:
    """ Pops a value off the end of an array.

        :param A: (list) Array to pop last element off of
        :return: (list) A new array with value removed from the end

        >>> A = [1, 2, 3]
        >>> pop(A)
        [1, 2]
    """
    if A is None:
        return []
    new_array = [None] * (len(A) - 1)
    for i in range(len(A) - 1):
        new_array[i] = A[i]
    return new_array


def lumberSelection(prices:list, n:int) -> float:
    """ return the optimal price obtained from cutting up a board

        :param prices: (list) Prices of different board lengths
        :param n: (int) Length of board in feet
        :return: (float) maximum obtainable price for board

        >>> prices =  [.25, 1.45, 3.58, 4.40, 5.18, 6.58, 8.28]
        >>> lumberSelection(prices, 2)
        1.45
    """
    wood = [1, 2, 4, 6, 8, 10, 12] #normally, I would not hardcode this, and would either make this
    # a global constant or pass this in with the prices, but since neither were allowed for this 
    # assignment I decided to hardcode them
    if prices is None or len(prices) < len(wood):
        return -1
    arr = [[-1 for _ in range(n + 1)] for _ in range(len(wood) + 1)]
    for i in range(len(wood) + 1):
        for j in range(n + 1):
            if i == 0 or j == 0:
                arr[i][j] = 0
                continue
            if wood[i - 1] > j:
                arr[i][j] = arr[i -1][j]
            else:
                arr[i][j] = max(arr[i -1][j], prices[i - 1] + arr[i][j - wood[i - 1]])
    return arr[len(wood)][n]

def calcPermutations(val:int) -> None:
    """ Prints all the permutations of change for the cash register problem.

        :param val: (int) bill to break into change
        :return: (None)

        >>> calcPermutations(5)
        1,1,1,1,1,
        1,1,1,2,
        1,2,2,
        5,
    """
    cash = [1, 2, 5, 10, 20, 50, 100] #normally, I would not hardcode this, and would either make this
    # a global constant or pass this in with the prices, but since neither were allowed for this 
    # assignment I decided to hardcode them
    ans = []
    if val == 0:
        print(f"0,", end='')
    def recurse(remaining, index, current):
        nonlocal ans
        if remaining == 0:
            ans = append(ans, list(current))
            return
        for i in range (index, len(cash)):
            piece = cash[i]
            if piece <= remaining:
                current = append(current, piece)
                recurse(remaining - piece, i, current)
                current = pop(current)
    recurse(val, 0, [])

    for option in ans:
        for a in option:
            print(f"{a},", end='')
        print()
        
def getNumberOfWays(change_amount:int, bill_list:list) -> int: 
    """ Returns the number of different combination of bills that are possible.

    :param change_amount: (int) value of the customers change in bills
    :param bill_list: (list) list of possible bills
    :return: (int) number of different combination of bills that are possible.

    >>> getNumberOfWays(5)
    4
    """
    if bill_list is None or change_amount is None:
        return -1
    n = len(bill_list)
    arr = [[0 for _ in range(change_amount + 1)] for _ in range(n + 1)]

    for i in range(n + 1):
        arr[i][0] = 1

    for i in range(1, n + 1):
        for j in range(1, change_amount + 1):
            curr = bill_list[i - 1]
            if curr > j:
                arr[i][j] = arr[i - 1][j]
            else:
                arr[i][j] = arr[i - 1][j] + arr[i][j - curr]
    return arr[n][change_amount]

def main():
    cash = [1, 2, 5, 10, 20, 50, 100]
    prices = [.25, 1.45, 3.58, 4.40, 5.18, 6.58, 8.28]
    print("_____________________")
    print("\nProblem 1 (lumberSelection):")
    print("_____________________")
    print("Test 1: price is 0")
    print(lumberSelection(prices, 0))
    print("_____________________")
    print("Test 2: prices is None")
    print(lumberSelection([], 10))
    print("_____________________")
    print("Test 3:")
    print(lumberSelection(prices, 10))
    print("_____________________")
    print("Test 4:")
    print(lumberSelection(prices, 12))
    print("_____________________")
    print("Test 5:")
    print(lumberSelection(prices, 1))
    print("_____________________")
    print("\nProblem 2 (calcPermutations):")
    print("_____________________")
    print("Test 1: val is 0")
    calcPermutations(0)
    print("_____________________")
    print("Test 2:")
    calcPermutations(1)
    print("_____________________")
    print("Test 3:")
    calcPermutations(10)
    print("_____________________")
    print("Test 4:")
    calcPermutations(3)
    print("_____________________")
    print("\nProblem 3 (getNumberOfWays):")
    print("_____________________")
    print("Test 1: change is 0")
    print(getNumberOfWays(0, cash))
    print("_____________________")
    print("Test 2 cash is None:")
    print(getNumberOfWays(3, None))
    print("_____________________")
    print("Test 3:")
    print(getNumberOfWays(3, cash))
    print("_____________________")
    print("Test 4:")
    print(getNumberOfWays(1, cash))
    print("_____________________")
    print("Test 5:")
    print(getNumberOfWays(4, cash))
    print("_____________________")



if __name__ == "__main__":
    main()
