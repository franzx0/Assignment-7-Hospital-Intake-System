class Patient:
    """Represents a patient waiting for emergency care."""
    
    def __init__(self, name, urgency):
        self.name = name
        self.urgency = urgency



class MinHeap:
    """Manages patients using a priority queue based on urgency."""
    
    def __init__(self):
        self.data = []
    
    def insert(self, patient):
        """Adds a new patient and reorders the heap."""
        self.data.append(patient)
        self.heapify_up(len(self.data) - 1)
    
    def heapify_up(self, index):
        """Restores heap property by moving a node up the tree."""
        while index > 0:
            parent_index = (index - 1) // 2
            
            if self.data[index].urgency < self.data[parent_index].urgency:
                self.data[index], self.data[parent_index] = self.data[parent_index], self.data[index]
                index = parent_index
            else:
                break
    
    def heapify_down(self, index):
        """Restores heap property by moving a node down the tree."""
        while True:
            smallest = index
            left_child = 2 * index + 1
            right_child = 2 * index + 2
            
            if (left_child < len(self.data) and 
                self.data[left_child].urgency < self.data[smallest].urgency):
                smallest = left_child
            
            if (right_child < len(self.data) and 
                self.data[right_child].urgency < self.data[smallest].urgency):
                smallest = right_child
            
            if smallest != index:
                self.data[index], self.data[smallest] = self.data[smallest], self.data[index]
                index = smallest
            else:
                break
    
    def remove_min(self):
        """Removes and returns the most urgent patient."""
        if len(self.data) == 0:
            return None
        
        min_patient = self.data[0]
        
        if len(self.data) == 1:
            self.data.pop()
            return min_patient
        
        self.data[0] = self.data.pop()
        self.heapify_down(0)
        
        return min_patient
    
    def peek(self):
        """Returns the most urgent patient without removing them."""
        if len(self.data) == 0:
            return None
        return self.data[0]
    
    def print_heap(self):
        """Prints each patient and their urgency level."""
        print("Current Queue:")
        for patient in self.data:
            print(f"- {patient.name} ({patient.urgency})")




# Test MinHeap including edge cases
if __name__ == "__main__":
   
    heap = MinHeap()
    heap.insert(Patient("Jordan", 3))
    heap.insert(Patient("Taylor", 1))
    heap.insert(Patient("Avery", 5))
    
    heap.print_heap()
    # Current Queue:
    # - Taylor (1)
    # - Jordan (3)
    # - Avery (5)
    
    print()
    next_up = heap.peek()
    print(next_up.name, next_up.urgency)  # Taylor 1
    
    print()
    served = heap.remove_min()
    print(served.name)  # Taylor
    heap.print_heap()
    # Current Queue:
    # - Jordan (3)
    # - Avery (5)
    
    # Test edge cases
    print("\n--- Edge Case Tests ---")
    
    # Test empty heap
    print("\n1. Empty heap:")
    empty_heap = MinHeap()
    print("peek() on empty:", empty_heap.peek())  # None
    print("remove_min() on empty:", empty_heap.remove_min())  # None
    
    # Test single element
    print("\n2. Single element:")
    single_heap = MinHeap()
    single_heap.insert(Patient("Solo", 5))
    print("peek():", single_heap.peek().name)  # Solo
    print("remove_min():", single_heap.remove_min().name)  # Solo
    print("peek() after removal:", single_heap.peek())  # None
    
    # Test multiple patients with same urgency
    print("\n3. Duplicate urgency values:")
    dup_heap = MinHeap()
    dup_heap.insert(Patient("Patient A", 3))
    dup_heap.insert(Patient("Patient B", 3))
    dup_heap.insert(Patient("Patient C", 3))
    dup_heap.insert(Patient("Patient D", 1))
    dup_heap.print_heap()
    
    # Test ordering
    print("\n4. Priority order test:")
    test_heap = MinHeap()
    test_heap.insert(Patient("Alice", 7))
    test_heap.insert(Patient("Bob", 2))
    test_heap.insert(Patient("Charlie", 4))
    test_heap.insert(Patient("Diana", 1))
    test_heap.insert(Patient("Eve", 9))
    
    print("Removing in priority order:")
    while test_heap.peek() is not None:
        patient = test_heap.remove_min()
        print(f"  {patient.name} (urgency: {patient.urgency})")
