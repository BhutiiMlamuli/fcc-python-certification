def hanoi_solver(n):
    # Initialize the three rods
    # Rod A (source) starts with all disks in descending order
    # Rod B (auxiliary) starts empty
    # Rod C (destination) starts empty
    rods = [list(range(n, 0, -1)), [], []]
    
    # List to store all moves (including starting position)
    moves = []
    
    # Add the starting position
    moves.append(format_rods(rods))
    
    # Solve the puzzle recursively
    def solve(num_disks, source, auxiliary, destination):
        if num_disks == 1:
            # Move one disk from source to destination
            disk = rods[source].pop()
            rods[destination].append(disk)
            moves.append(format_rods(rods))
        else:
            # Move n-1 disks from source to auxiliary (using destination as helper)
            solve(num_disks - 1, source, destination, auxiliary)
            
            # Move the largest disk from source to destination
            disk = rods[source].pop()
            rods[destination].append(disk)
            moves.append(format_rods(rods))
            
            # Move n-1 disks from auxiliary to destination (using source as helper)
            solve(num_disks - 1, auxiliary, source, destination)
    
    # Start the recursive solution
    # Parameters: number of disks, source rod (0), auxiliary rod (1), destination rod (2)
    solve(n, 0, 1, 2)
    
    # Return all moves joined by newlines
    return "\n".join(moves)

def format_rods(rods):
    # Format the three rods as string representations of their lists
    return f"{rods[0]} {rods[1]} {rods[2]}"

# Test the implementation
if __name__ == "__main__":
    # Test with 2 disks
    print("Tower of Hanoi with 2 disks:")
    print(hanoi_solver(2))
    print("\n" + "="*30 + "\n")
    
    # Test with 3 disks
    print("Tower of Hanoi with 3 disks:")
    print(hanoi_solver(3))
    print("\n" + "="*30 + "\n")
    
    # Test with 4 disks
    print("Tower of Hanoi with 4 disks:")
    print(hanoi_solver(4))