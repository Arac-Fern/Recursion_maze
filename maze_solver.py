"""Maze Solver Module"""

# Aracely
# CIS 226
# Sept. 28, 2026


class MazeSolver:
    """This class is used for solving a 2d list maze.

    You might want to add other methods to help you out.
    A print maze method would be very useful, and probably necessary to print the solution.
    If you are real ambitious, you could make a separate class to handle that.
    """

    def __init__(self):
        """Constructor for MazeSolver"""

        # NOTE: Though not required, you may wan to define some class level
        # variables here that you are able to access and set anywhere during
        # recursion. This is why the init constructor is defined here for you.
        pass

    def solve_maze(self, maze, x_start, y_start):
        """Solve Maze method

        This is the public method that will allow someone to use this class to solve the maze.
        Feel free to change the return type, or add more parameters if you like.
        But, it can be done exactly as it is here without adding anything other
        than code in the body.
        """

        # Begin traversing the maze
        self._maze_traversal(maze, x_start, y_start)

    def _maze_traversal(self, maze, current_x, current_y):
        """Recursive Maze Traversal method

        This should be the recursive method that gets called to solve the maze.
        Feel free to have it return something if you would like. But, it can be
        done without having it return anything. Also feel free to change the
        signature to take in parameters that you might need.

        This is only a very small starting point.
        More than likely you will need to pass in at a minimum the current position
        in X and Y maze coordinates. EX: _maze_traversal(current_x, current_y)
        """

        # Base case, the program has reached the edge of the maze.
        if current_x == len(maze) - 1 or current_y == len(maze) - 1:
            # Adds final location marker
            maze[current_y][current_x] = "x"
            # Print solved maze
            self._print_maze(maze)
            # Inform the user the maze has been completed
            print("Finished")

        else:
            # Prints maze
            self._print_maze(maze)

            # Begins to check for a travel-able path
            # Checks the slot to the right
            if maze[current_y][current_x + 1] == ".":
                # Marks current location
                maze[current_y][current_x] = "x"
                # Moves current position one slot to the right
                self._maze_traversal(maze, current_x + 1, current_y)
                # On the return, marks current location as traveled
                maze[current_y][current_x] = "o"

            # Checks the slot to the left
            if maze[current_y][current_x - 1] == ".":
                # Marks current location
                maze[current_y][current_x] = "x"
                # Moves current position one slot to the left
                self._maze_traversal(maze, current_x - 1, current_y)
                # On the return, marks current location as traveled
                maze[current_y][current_x] = "o"

            # Checks the below slot
            if maze[current_y + 1][current_x] == ".":
                # Marks current location
                maze[current_y][current_x] = "x"
                # Moves current position one slot downwards
                self._maze_traversal(maze, current_x, current_y + 1)
                # On the return, marks current location as traveled
                maze[current_y][current_x] = "o"

            # Checks the above slot
            if maze[current_y - 1][current_x] == ".":
                # Marks current location
                maze[current_y][current_x] = "x"
                # Moves current position one slot upwards
                self._maze_traversal(maze, current_x, current_y - 1)
                # On the return, marks current location as traveled
                maze[current_y][current_x] = "o"

            # Marks a dead end
            maze[current_y][current_x] = "o"

    def _print_maze(self, maze):
        """Prints the current state of the maze"""

        # Print spacing line
        print()
        # Separates the lines of the maze
        for line in maze:
            # Separates the characters of each line
            for char in line:
                # Prints each character
                print(char, end="")

            # Starts a new line of the maze
            print()
