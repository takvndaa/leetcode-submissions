# Design a Singly Linked List
# A collection of list nodes connected by pointers
# Nodes made up of a value and a pointer to the next node
# A list that keeps track of the head and the tail
# Gets elements by index returns -1 if element not found
# Inserts at head
# Inserts at tail
# Removes elements by index and returns bool if element found
# Gets all values and returns a list of them

class ListNode:
    def __init__(self, val: int, next = None):
        self.value = val
        self.next = next

class LinkedList:
    
    def __init__(self):
        self.head = ListNode(None)
        self.tail = self.head

    def get(self, index: int) -> int:
        # Input : int index i, ith node 0-indexed
        # Output : int value, value of ith node 0-indexed
        # Return -1 if value not in list
        # Index guaranteed to be greater than or equal to 0
        # Example [1, 2], i = 5, return -1
        # Test cases, [], 0, head and tail value and next both None
        # Should return -1
        # [1], 0, head and tail value both 1 and next None
        # Return head value
        # [1], 1, head and tail value both 1 and next None
        # Index greater than 0 return -1
        # [1, 2], 0 head and tail different, initialize counter
        # start at head and check if counter equal to index 
        # If not increment counter and check next node 
        # After all nodes if counter less than index return - 1
        # [1,2], 0 returns 1
        # [1,2], 1 returns 2
        # [1,2], 2 returns -1
        # [1,2,3,4,5], 4 returns 5
        # [1,2, 3,4,5], 7 returns -1
        
        if self.head == self.tail and self.head.value == None:
            return -1
        if self.head == self.tail and self.head.value != None and index < 1:
            return self.head.value
        count = 0
        curr = self.head
        while curr:
            if count == index:
                return curr.value
            count += 1
            curr = curr.next
        
        return -1

    def insertHead(self, val: int) -> None:
        # Input int val
        # Output none
        # Insert at head
        # [None]
        # [0]
        if self.head == self.tail and self.head.value == None:
            self.head.value = val
            return
        node = ListNode(val)
        node.next = self.head
        self.head = node
        return
        
        

    def insertTail(self, val: int) -> None:
        # Input: int value
        # Output None
        # Insert value at tail
        # [None], head and tail both none, change none to value
        # [0], head and tail both a value, change tail.next = node and tail to tail.next
        # [0, 1]
        if self.head == self.tail and self.tail.value == None:
            self.head.value = val
            return
        node = ListNode(val)    
        self.tail.next = node
        self.tail = self.tail.next
        return
        

        

    def remove(self, index: int) -> bool:
        # Input: int index of element to remove
        # Output: Bool if element was found and removed
        # Constraints: index will be greater than or equal to zero
        # Example [None], head and tail equal and None, return false
        # [0], 0 head and tail equal and not none, index is zero
        # [0], 1 head and tail equal and not none, index not zero
        # [0, 1], 0, return True, head and tail not equal, index 0, change head
        # [0, 1], 1, return True, head and tail not equal, removing at tail. at index - 1 next nodes, next node is none, next next = None and tail is next 
        # [0, 1] 2, return False, out of bounds, curr is none
        # [0, 1, 2], 1, return True 
        if self.head == self.tail and self.head.value == None:
            return False

        if self.head == self.tail and self.head.value != None:
            if index == 0:
                self.head.value = None
                return True

            else:
                return False

        if index == 0:
            self.head = self.head.next
            return True

        count = 0
        curr = self.head

        while curr:
            if count == index - 1:
                if curr.next and curr.next.next == None:
                    curr.next = None
                    self.tail = curr
                    return True

                if curr.next and curr.next.next != None:
                    curr.next = curr.next.next
                    return True
            count += 1
            curr = curr.next

        return False

        

    def getValues(self) -> List[int]:
        #  Input: none
        # Output: list of values
        # Constraints: none
        # Examples: [], return []
        # [0], return [0]
        # [1, 2], return [0,1]

        if self.head == self.tail and self.head.value == None:
            return []
        curr = self.head
        values = []
        while curr:
            values.append(curr.value)
            curr = curr.next
        
        return values
        
