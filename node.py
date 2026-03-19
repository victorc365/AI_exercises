class Node:
    def __init__(self, position, parent=None):
        self.position = position # Position of the node in the maze (row, col)
        self.parent = parent # Parent node (used for path reconstruction)
        self.g = 0 # Cost from start to current node
        self.h = 0 # Heuristic cost from current node to end
        self.f = 0 # Total cost (g + h)

    
    def __eq__(self, other):
        return self.position == other.position # Nodes are equal if their positions and parents are the same    
    
    
    def __lt__(self, other):
        return self.f < other.f # Nodes are compared based on their total cost (f)
    
    def __repr__(self):
        return f"Node(position={self.position}, g={self.g}, h={self.h}, f={self.f}, father={self.parent.position if self.parent else None})" # String representation of the node for debugging purposes
    
    def calculate_costs(self, end_node):
        if self.parent:
            self.g = self.parent.g + 1 if self.parent else 0 # Cost from start to current node (increment by 1 from parent)
        else:
            self.g = 0 # If there is no parent, g cost is 0 (this is the start node)
        self.h = abs(self.position[0] - end_node.position[0]) + abs(self.position[1] - end_node.position[1]) # Heuristic cost (Manhattan distance)
        print(f"Calculating costs for node {self.position}: g={self.g}, h={self.h}") # Print the calculated costs for debugging purposes
        self.f = self.g + self.h # Total cost (g + h)