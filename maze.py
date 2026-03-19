import pygame
from node import Node
import copy

# Initialize all imported Pygame modules
pygame.init()

# Define constants for screen width and height
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

# Create the screen object (our "canvas")
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

# Set the window caption
pygame.display.set_caption("Maze Runner")

# Create a clock object to control frame rate
clock = pygame.time.Clock()

# Main game loop flag
running = True

maze_matrix = [
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, 1, 1, 1, 1, 1, 1, 0, 1],
    [1, 0, 1, 0, 0, 0, 0, 1, 0, 1],
    [1, 0, 1, 0, 1, 1, 0, 1, 0, 1],
    [1, 0, 1, 0, 1, 0, 0, 1, 0, 1],
    [1, 0, 1, 0, 1, 0, 1, 1, 0, 1],
    [1, 2, 0, 0, 1, 0, 0, 0, 0, 1],
    [1, 1, 1, 1, 1, 3, 1, 1 ,1 ,1]
]


def expand_node(node, maze):
    # Example function to expand a node and generate its neighbors (you can replace this with your actual expansion logic)
    c_node = copy.deepcopy(node) # Create a deep copy of the current node to avoid modifying the original node
    neighbors = []
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)] # Right, Down, Left, Up
    for direction in directions:
        print(f"Expanding node at position: {c_node.position} in direction: {direction}") # Print the current node's position and the direction being expanded for debugging purposes
        new_row = c_node.position[0] + direction[0]
        new_col = c_node.position[1] + direction[1]
        if 0 <= new_row < len(maze) and 0 <= new_col < len(maze[0]) and maze[new_row][new_col] != 1: # Check if the new position is within bounds and not a wall
            neighbors.append(Node((new_row, new_col), parent=c_node)) # Create a new node for the neighbor and set the current node as its parent
            print(f"Generated neighbor at position: {(new_row, new_col)}") # Print the generated neighbor's position for debugging purposes
    return neighbors # Return the list of neighbor nodes

def a_star_search(maze, start, end):
    # Example function for A* search algorithm (you can replace this with your actual implementation)
    # This is just a placeholder and does not contain the actual A* logic
    nodos_frontera = [] # List to hold nodes in the frontier
    nodos_visitados = [] # List to hold visited nodes
    start_node = Node(start) # Create a node for the start position
    end_node = Node(end) # Create a node for the end position
    nodos_frontera.append(start_node) # Add the start node to the frontier
    while   len(nodos_frontera) > 0: # Loop until there are nodes in the frontier
        # order nodos frontera by f cost and get the node with the lowest f cost
        nodos_frontera = sorted(nodos_frontera, key=lambda node: node.f) # Sort the frontier nodes by their f cost
        current_node = copy.deepcopy(nodos_frontera.pop(0)) # Get the node with the lowest f cost (initially the start node)
        current_node.calculate_costs(end_node) # Calculate the costs (g, h, f) for the current node
        print(f"Current node: {current_node}") # Print the current node for debugging purposes
        # check is the current node is the end node
        if current_node.position == end_node.position: # If the current node's position is the same as the end node's position
            print("End node reached!") # Print a message indicating that the end node has been reached
            return current_node # Return the current node (which is the end node)
        else: # If the current node is not the end node, continue searching
            # visit the current node (add it to the visited list)
            nodos_visitados.append(current_node)
            print(f"Visited nodes: {nodos_visitados}") # Print the list of visited nodes for debugging purposes
            # expand the current node (generate its neighbors)
            neighbors = expand_node(current_node, maze) # Get the neighbors of the current node
            print(f"Neighbors: {neighbors}") # Print the neighbors for debugging purposes
            # check ist not visited and not in the frontier
            for neighbor in neighbors: # Loop through each neighbor node
                if neighbor not in nodos_visitados and neighbor not in nodos_frontera: # If the neighbor node has not been visited and is not in the frontier
                    neighbor.calculate_costs(end_node) # Calculate the costs (g, h, f) for the neighbor node
                    nodos_frontera.append(neighbor) # Add the neighbor node to the frontier
            print(f"Frontier: {nodos_frontera}") # Print the current frontier for debugging purposes
    return [] # Return an empty path for now


# search path
solution_node = a_star_search(maze_matrix, (7, 1), (8, 5)) # Call the A* search function with the maze, start position, and end position
if solution_node: # If a solution node is found
    path = [] # List to hold the path from start to end
    current = solution_node # Start with the solution node
    while current: # Loop until there are no more parent nodes
        path.append(current.position) # Add the current node's position to the path
        current = current.parent # Move to the parent node
    path.reverse() # Reverse the path to get it from start to end
    print("Path found:", path) # Print the found path
else: # If no solution node is found
    print("No path found") # Print a message indicating that no path was found  


# -------- Main Program Loop -----------
while running:
    # --- Event Handling ---
    # Poll for events (user input, window close, etc.)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False # Exit the game loop
            break;

    # --- Game Logic ---
    # Add your game logic here (moving objects, collision detection, etc.)
    

    def draw_maze():
        # Example function to draw a simple maze (you can replace this with your actual maze drawing code)
        # --- Drawing Code ---
        # First, fill the screen with a color to clear the previous frame
        screen.fill((255, 255, 255)) # White background
        wall_color = (0, 0, 0) # Black color for walls
        cell_size = 50 # Size of each cell in the maze  
        for row in range(len(maze_matrix)):
            for col in range(len(maze_matrix[row])):
                if maze_matrix[row][col] == 1: # If it's a wall
                    pygame.draw.rect(screen, wall_color, (col * cell_size, row * cell_size, cell_size, cell_size))  
                elif maze_matrix[row][col] == 2: # If it's the start point
                    pygame.draw.rect(screen, (0, 255, 0), (col * cell_size, row * cell_size, cell_size, cell_size)) # Green color for start
                elif maze_matrix[row][col] == 3: # If it's the end point
                    pygame.draw.rect(screen, (255, 0, 0), (col * cell_size, row * cell_size, cell_size, cell_size)) # Red color for end
        pygame.display.flip()
        clock.tick(60)

    def update_game():
        # Example function to update game state (you can replace this with your actual game logic)
        cell_size = 50 # Size of each cell in the maze 
        if path: # If there is a path found
            print("Updating game state with the found path...") # Print a message indicating that the game state is being updated with the found path
            # Update the game state with the found path
            for position in path:
                print(f"Moving to position: {position}") # Print the current position being moved to for debugging purposes
                # Here you can add code to move a player or an object along the path in the game
                pygame.draw.rect(screen, (255, 255, 191), (position[1] * cell_size, position[0] * cell_size, cell_size, cell_size)) # Draw a yellow rectangle to represent the player moving along the path
                pygame.time.delay(100) # Delay to visualize the movement (you can adjust this as needed)
                pygame.display.flip()
                clock.tick(60)
        return        

   
    draw_maze() # Call the function to draw the maze
    # Draw game elements here (shapes, images, etc.)

    update_game() # Call the function to update the game state (e.g., move objects, check for collisions, etc.)
    # --- Update Screen ---
    # Update the full display surface to the screen
    #running = False # Set running to False to exit the loop after one iteration (you can remove this line to keep the game running)

    pygame.display.flip()

    # Limit to 60 frames per second
    clock.tick(60)

# Quit the game engine once the loop is finished
pygame.quit()
