class DoctorNode:
    """Represents a doctor in the reporting hierarchy."""
    
    def __init__(self, name):
        self.name = name
        self.left = None
        self.right = None



class DoctorTree:
    """Manages the binary tree structure of doctor reports."""
    
    def __init__(self):
        self.root = None
    
    def insert(self, parent_name, employee_name, side):
        """
        Adds a new doctor under a specified parent node on the given side.
        
        Args:
            parent_name (str): The name of the parent doctor
            employee_name (str): The name of the new doctor to insert
            side (str): Either "left" or "right"
            
        Returns:
            bool: True if insertion was successful, False otherwise
        """
        if side not in ["left", "right"]:
            return False
        
        if self.root is None:
            return False
        
        parent_node = self._find_node(self.root, parent_name)
        
        if parent_node is None:
            return False
        
        new_node = DoctorNode(employee_name)
        
        if side == "left":
            parent_node.left = new_node
        else:
            parent_node.right = new_node
        
        return True
    
    def _find_node(self, current, target_name):
        """Helper method to find a node with the given name."""
        if current is None:
            return None
        
        if current.name == target_name:
            return current
        
        left_result = self._find_node(current.left, target_name)
        if left_result is not None:
            return left_result
        
        return self._find_node(current.right, target_name)
    
    def preorder(self, node):
        """Returns a list of doctor names using preorder traversal (Root -> Left -> Right)."""
        if node is None:
            return []
        
        result = []
        result.append(node.name)
        result.extend(self.preorder(node.left))
        result.extend(self.preorder(node.right))
        
        return result
    
    def inorder(self, node):
        """Returns a list of doctor names using inorder traversal (Left -> Root -> Right)."""
        if node is None:
            return []
        
        result = []
        result.extend(self.inorder(node.left))
        result.append(node.name)
        result.extend(self.inorder(node.right))
        
        return result
    
    def postorder(self, node):
        """Returns a list of doctor names using postorder traversal (Left -> Right -> Root)."""
        if node is None:
            return []
        
        result = []
        result.extend(self.postorder(node.left))
        result.extend(self.postorder(node.right))
        result.append(node.name)
        
        return result




# Test DoctorTree and DoctorNode
if __name__ == "__main__":
    
    tree = DoctorTree()
    tree.root = DoctorNode("Dr. Croft")
    
    # Insert values
    tree.insert("Dr. Croft", "Dr. Goldsmith", "right")
    tree.insert("Dr. Croft", "Dr. Phan", "left")
    tree.insert("Dr. Phan", "Dr. Carson", "right")
    tree.insert("Dr. Phan", "Dr. Morgan", "left")
    
    # Test the traversals
    print(tree.preorder(tree.root))  # ["Dr. Croft", "Dr. Phan", "Dr. Morgan", "Dr. Carson", "Dr. Goldsmith"]
    print(tree.inorder(tree.root))  # ["Dr. Morgan", "Dr. Phan", "Dr. Carson", "Dr. Croft", "Dr. Goldsmith"]
    print(tree.postorder(tree.root))  # ["Dr. Morgan", "Dr. Carson", "Dr. Phan", "Dr. Goldsmith", "Dr. Croft"]
    
    # Test edge cases
    print("\nEdge case tests:")
    print("Insert with invalid parent:", tree.insert("Dr. Nobody", "Dr. Smith", "left"))  # False
    print("Insert with invalid side:", tree.insert("Dr. Croft", "Dr. Lee", "middle"))  # False
    
    empty_tree = DoctorTree()
    print("Insert into empty tree:", empty_tree.insert("Dr. Croft", "Dr. Phan", "left"))  # False


"""
DESIGN MEMO:

Why should a tree be the right choice to use in the doctor structure?  
It is ideal to use trees to demonstrate the relationship between doctors in a hospital.
Doctors are nodes and their subordinates are only children.
It provides a stringent-forward chain of command.
The arrangement of trees with people on top gives the same impression as the flow of authority with senior doctors on top and their respective teams on the lower side, and you can just look at the trees and zup and down doctors.  

In what cases can a software engineer apply either preorder, inorder, or postventions?  
Preorder is superior to copying a tree or dumping its structure: you come to the root of a tree then the children.
A binary search tree inorder will print out sorted data hence it is useful in the production of a report that requires order.
Postorder is good where you must clean up or do calculations up the tree process all the children first then the parent like deleting nodes or adding salaries.
Preorder Could be used in a hospital system to create a top-down org chart and postorder to count the number of staff members who report to each manager.  

Is the use of heaps in simulations of real time systems such aservice to emergency intake?  
Sorted Heaps will store items in order of priority and you are able to access the highest priority patient in constant time.
Which is in contrast to re-sorting the entire patient list each time some person appeared (O(n log n)) a heap only requires O(log n) to add or remove a person.
The fact that speed is important in an ER because patients continue to come through and you must make decisions immediately.
The stack ensures that a case with the highest urgency will get served first but the queue still gets served smoothly as the parameters vary.
"""
