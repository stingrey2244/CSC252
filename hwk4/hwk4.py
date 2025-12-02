# Name:  - Rey Snyder <br>
# Peers:  - N/A <br>
# References: <br> 
# 1: https://www.cs.hmc.edu/~geoff/classes/hmc.cs070.200101/homework10/hashfuncs.html <br>
# 2: https://csweb.wooster.edu/dbyrnes/cs200/htmlNotes/hash_func.htm  <br>
# <br>
import math # pyright: ignore[reportUnusedImport]
import time
import csv        # Used to read a .csv file.

### DO NOT EDIT ###
def new_array(size: int):
    """ Creates a new array of a given size.
    :param size: (int) the number of 0s you want in the array
    :return : (list) the array with zeros 
    >>> new_array(3)
    [0,0,0]
    """
    L = [0] * size
    return L

class HashNode:
    """Class to instantiate linked list node objects, with both a key and a value.
    >>> node = HashNode(7, "Matt Damon")
    >>> print(node)
    {key:7, value:Matt Damon}
    """
    
    def __init__(self, key:int, value:str) -> None:
        """ Constructor of new node with a key and value. Initially nodes do not have a next value.
        :param key: (int) the key that will be added to the node
        :param value: (str) the value that will be added to the node
        :return : (HashNode) a pointer to the object
        """
        self.key = key
        self.value = value
        self.next = None
        
    def __str__(self) -> str:
        """ Returns a string representation of the object.
        :return : (str) a string description of the HashNode object.
        """
        return "{key:" + str(self.key) + ", value:" + self.value + "}"     
### END OF DO NOT EDIT###

# Hint: create a linked list class here...
class LinkedList:
    """ Singly linked list class out of HashNode objects. 
    """
    def __init__(self):
        """ Initializes an empty linked list.

        """
        self.head = None

    def __str__(self) -> str:
        """ Returns a string representation of the linked list.

        :return: (str) String of all nodes in the linked list.

        >>> l = LinkedList()
        >>> l.insert(1, "a")
        True
        >>> l.insert(2, "b")
        True
        >>> print(l)
        {(1: a) -> (2: b)}
        """
        str = "{"        
        curr = self.head
        while curr:
            str += f"({curr.key}: {curr.value})"
            if curr.next:
                str += " -> "
            curr = curr.next
        str += "}"
        return str

    def insert(self, key: int, value: str) -> bool:
        """ Inserts a node, takes a key and value (updates if value exists).

        :param key: (int)  Key to insert or update.
        :param value: (str)  Value to associated with given key.
        :return: (bool) True (if insertion was successful).
        
        >>> l = LinkedList()
        >>> l.insert(1, "a")
        True
        >>> l.insert(2, "b")
        True
        >>> print(l)
        {(1: a) -> (2: b)}
        """
        node = HashNode(key, value)
        
        if not self.head:
            self.head = node
            return True
        
        curr = self.head
        while curr:
            if curr.key == key:
                curr.value = value
                return True
            
            if not curr.next:
                break
            curr = curr.next
        curr.next = node
        return True

    def remove(self, key: int) -> bool:
        """ Removes  node with the given key from the list (if it exists).

        :param key: (int) key of the node to remove.
        :return: (bool) True (if the node was removed).

        >>> l = LinkedList()
        >>> l.insert(1, "a")
        True
        >>> print(l)
        {(1: a)}
        >>> l.remove(1)
        True
        >>> print(l)
        {}
        >>> l.remove(2)
        False
        """
        if not self.head:
            return False

        if self.head.key == key:
            self.head = self.head.next
            return True
        
        prev = self.head
        curr = self.head.next

        while curr:
            if curr.key == key:
                prev.next = curr.next
                return True
            prev = curr
            curr = curr.next
        return False

    def get(self, key: int) -> str | None:
        """ Returns the value associated w the key (or None if not found).

        :param key: (int) Key to find.
        :return: (str or None) Value corresponding to the key or None.

        >>> l = LinkedList()
        >>> l.insert(1, "a")
        True
        >>> l.get(1)
        'a'
        >>> l.get(2) is None
        True
        """
        curr = self.head
        while curr:
            if curr.key == key:
                return curr.value
            if not curr.next:
                break
            curr = curr.next
        return None
    
    def contains(self, key: int) -> bool:
        """ Checks if  list contains a node with a given key.

        :param key: (int) Key to check.
        :return: (bool) True if the key exists, False otherwise.

        >>> l = LinkedList()
        >>> l.insert(1, "a")
        True
        >>> l.contains(1)
        True
        >>> l.contains(2)
        False
        """
        return self.get(key) is not None

    def is_empty(self) -> bool:
        """ Returns True if the list is empty, otherwise False.

        :return: (bool) Whether the linked list is empty.

        >>> l = LinkedList()
        >>> l.is_empty()
        True
        >>> l.insert(1, "a")
        True
        >>> l.is_empty()
        False
        """
        return self.head is None

    def length(self) -> int: 
        """ Returns the number of nodes in the linked list.

        :return: (int) number of nodes.

        >>> l = LinkedList()
        >>> l.length()
        0
        >>> l.insert(1, "a")
        True
        >>> l.insert(2, "b")
        True
        >>> l.length()
        2
        """ 
        if not self.head:
            return 0
        
        count = 0
        curr = self.head
        while curr:
            count += 1
            curr = curr.next
    
        return count
        
    
class HashTable:
    """ Implements a hash table using linked lists and an array """
    def __init__(self, size:int, hash_choice:int) -> None:
        """ Initializes  hash table with given size and hash function choice.

        :param size: (int) Num of buckets in the table.
        :param hash_choice: (int) Which hash function to use.

        >>> table = HashTable(10, 0)
        """
        self.size = size
        self.hash_choice = hash_choice                  # Which hash function you will use.
        self.table = [None] * size
        pass
    
    def __str__(self) -> str:
        """ Returns string representation of the hash table.

        :return: (str) Every bucket's index and contents.

        >>> table = HashTable(1, 0)
        >>> table.insert(1, "blue")
        True
        >>> print(table)
        0:{(1: blue)}
        ========================
        """
        result = ""
        for i, item in enumerate(self.table):
            result += f"{i}:{item}\n"
            result += "========================\n"
        return result

    def hashFunc(self, key:int) -> int|None:
        """ Finds index for a given key using the hash function.

        :param key: (int) key to hash.
        :return: (int or None)  index in the table or None if invalid.

        >>> table = HashTable(10, 1)
        >>> table.hashFunc(123)
        0
        """
        A = (math.sqrt(5)- 1)/2
        if type(key) != int:
            return None
        if self.hash_choice == 0:
            return hash(key) % self.size    #Embedded Python hash function.
        elif self.hash_choice == 1:
            return 0    #Everything in the hash is stored in a single linked list.
        elif self.hash_choice == 2:
            return (key * (key + 3)) % self.size #see reference 1
        elif self.hash_choice == 3:
            w = 32 # assumes 32 bit words
            p = math.floor(math.log2(self.size))
            s = math.floor(A * 2**w)
            x = key * s
            return x >> (w-p) & (self.size - 1) #see reference 1 & 2 
            # ^ masking to fit the range (courtesy of my CS 231 notes)
        elif self.hash_choice == 4:
            s = key * A
            x = s % 1.0
            return math.floor(self.size * x) #see reference 1
        return None
    
    def insert(self, key:int, val:str) -> bool:
        """ Inserts or updates the key-value pair in the hash table.

        :param key: (int) The key to insert.
        :param val: (str) The value associated with the key.
        :return: (bool) True if insertion was successful.

        >>> table = HashTable(5, 0)
        >>> table.insert(1, "a")
        True
        """
        index = self.hashFunc(key)
        if self.table[index] is None:
            self.table[index] = LinkedList()
        self.table[index].insert(key, val)
        return True

    def getValue(self, key:int) -> str|None:
        """ gets the value for the given key if it exists.

        :param key: (int) Key to look up.
        :return: (str or None) Associated value or None if not found.

        >>> table = HashTable(5, 0)
        >>> table.insert(2, "b")
        True
        >>> table.getValue(2)
        'b'
        """
        index = self.hashFunc(key)
        items = self.table[index]
        if items is None:
            return None
        return items.get(key)

    def remove(self, key:int) -> bool:
        """ Removes the key and its value from the hash table.

        :param key: (int)  Key to remove.
        :return: (bool) True if removal succeeded, False otherwise.

        >>> table = HashTable(5, 0)
        >>> table.insert(3, "c")
        True
        >>> table.remove(3)
        True
        >>> table.remove(3)
        False
        """
        index = self.hashFunc(key)
        items = self.table[index]
        if items is None:
            return False
        return items.remove(key)

    def isOverLoadFactor(self) -> bool:
        """ Checks if the load factor > 0.7.

        :return: (bool) True if load factor > 0.7, False otherwise.

        >>> table = HashTable(2, 0)
        >>> table.isOverLoadFactor()
        False
        """
        count = 0
        for val in self.table:
            if val: count+= 1
        if count/(len(self.table)) > .7:
            return True
        return False
    
    def reHash(self) -> bool:
        """ Doubles the table size and rehashes all entries.

        :return: (bool) True if rehashing was successful.

        >>> table = HashTable(2, 0)
        >>> table.insert(1, "a")
        True
        >>> table.insert(2, "b")
        True
        >>> table.reHash()
        True
        >>> table.size
        4
        """
        old_table = self.table
        self.size = self.size * 2
        self.table = [None] * self.size

        for items in old_table:
            if items:
                curr = items.head
                while curr:
                    self.insert(curr.key, curr.value)
                    curr = curr.next
        return True

def testMain() -> None:            
    # Use this function to test your code as you develop, especially your singly-linked list. 
    # Review, but do not use, profileMain or releaseMain until you are well into development.

    # note: I used the command line and releaseMain() -> which I edited, to test my functions, I hope this is acceptable, 
    # I assumed that since test cases were already provided I would not have to write my own extended test cases
    pass


def releaseMain() -> None:
    # You should update these three values as you test your implementation.
    hash_to_test = 4   
    initial_bucket_size = 500 
    initial_num_to_add = 100

    hash_table = HashTable(initial_bucket_size, hash_to_test)
    with open('hwk4-people.csv') as csv_file:    
        csv_reader = csv.reader(csv_file, delimiter=',')
        header = csv_reader.__next__() # pyright: ignore[reportUnusedVariable]
        for row_iterator in range(initial_num_to_add): # pyright: ignore[reportUnusedVariable]
            row = csv_reader.__next__()
            hash_table.insert(int(row[0]),row[1])
        print("Hash Map Initialized")
                
        option = ""
        while option != "QUIT":
            option = input("Select an option (ADD, GET, REMOVE, PRINT, CHECK, REHASH, QUIT): ").upper()        

            if option == "ADD":
                row = csv_reader.__next__()
                hash_table.insert(int(row[0]),row[1])
                print("Added - Key:", int(row[0]), "\tValue:", row[1])
            elif option == "GET":
                key = int(input("Which # would you like to get the value of? "))
                val = hash_table.getValue(key)
                if val is None:
                    print("Error,", key, "not found.")
                else:
                    print(val)
            elif option == "REMOVE":
                key = int(input("Which # would you like to remove? "))
                suc = hash_table.remove(key)
                if suc:
                    print(key, "was removed.")
                else:
                    print("Error,", key, "was not removed.")                    
            elif option == "PRINT":
                print(hash_table)   # calls the __str__ method.  
            elif option == "CHECK":
                isOver = hash_table.isOverLoadFactor()
                if isOver:
                    print("Your load factor is over 0.7, it's time to rehash.")
                else:
                    print("Load factor is ok.")
            elif option == "REHASH":
                suc = hash_table.reHash()
                if suc:
                    print("Rehash was successful.")
                else:
                    print("ERROR: rehash failed.")
            elif option == "QUIT" or option == "Q":
                break 
            else:
                print("Error: invalid input, please try again.")
                
        print("Goodbye!")
            

def profilerMain() -> None:    
    # You should update these three values as you profile your implementation.
    num_hash_implemented = 5    
    initial_bucket_size = 1000 
    initial_num_to_add = 200
    trials = 500

    for i in range(0, num_hash_implemented):      
        total_time = 0.0  

        for trial in range(trials):
            hash_table = HashTable(initial_bucket_size, i)
            last_key = None
            with open('hwk4-people.csv') as csv_file:    
                csv_reader = csv.reader(csv_file, delimiter=',')
                header = csv_reader.__next__()  # pyright: ignore[reportUnusedVariable]
                for row_iterator in range(initial_num_to_add): # pyright: ignore[reportUnusedVariable]
                    row = csv_reader.__next__()
                    hash_table.insert(int(row[0]),row[1])
                    last_key = int(row[0])
                #print("Hash Map", i, "Initialized")
                start_time_create = time.time()    # Get start Time.
                #### Start of code you want to profile ####
                
                # Add/Edit code to profile
                #add code:
                #row = csv_reader.__next__() 
                #hash_table.insert(int(row[0]),row[1])
                #get code:
                #hash_table.getValue(last_key)
                #remove code:
                hash_table.remove(last_key) 
                #### End of code you want to profile ####
                end_time_create = time.time()      # Get end Time. 
                total_time += (end_time_create - start_time_create)  
        print("Hash Map", i, "Test \tTime:", (total_time/trials), "seconds.")
        
    

if __name__ == "__main__":
    # Swap these options to profile or test your code.
    #testMain()
    profilerMain()     
    #releaseMain()
    
