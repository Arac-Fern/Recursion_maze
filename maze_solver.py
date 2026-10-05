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
            # Print solved maze
            self._print_maze(maze)
            # Inform the user the maze has been completed
            print("finished")
            pass

        # Avoids index errors
        try:
            # Create return value
            return_val = False

            # Begins to check for a travel-able path
            # Checks the slot to the right
            if maze[current_y][current_x + 1] == ".":
                # Prints current maze condition and changes return val
                return_val = self._continue_path(maze, current_x, current_y, "x")
                # Moves current position one slot to the right
                current_x += 1

            # Checks the slot to the left
            if maze[current_y][current_x - 1] == ".":
                # Prints current maze condition and changes return val
                return_val = self._continue_path(maze, current_x, current_y, "x")
                # Moves current position one slot to the left
                current_x -= 1

            # Checks the below slot
            if maze[current_y + 1][current_x] == ".":
                # Prints current maze condition and changes return val
                return_val = self._continue_path(maze, current_x, current_y, "x")
                # Moves current position one slot downwards
                current_y += 1

            # Checks the above slot
            if maze[current_y - 1][current_x] == ".":
                # Prints current maze condition and changes return val
                return_val = self._continue_path(maze, current_x, current_y, "x")
                # Moves current position one slot upwards
                current_y -= 1

            # Starts checking for already traveled paths if there are no new ones.
            if return_val is False:
                # Checks the slot to the right
                if maze[current_y][current_x + 1] == "x":
                    # Prints current maze condition and changes return val
                    return_val = self._continue_path(maze, current_x, current_y, "o")
                    # Moves current position one slot to the right
                    current_x += 1

                # Checks the slot to the left
                if maze[current_y][current_x - 1] == "x":
                    # Prints current maze condition and changes return val
                    return_val = self._continue_path(maze, current_x, current_y, "o")
                    # Moves current position one slot to the left
                    current_x -= 1

                # Checks the below slot
                if maze[current_y + 1][current_x] == "x":
                    # Prints current maze condition and changes return val
                    return_val = self._continue_path(maze, current_x, current_y, "o")
                    # Moves current position one slot downwards
                    current_y += 1

                # Checks the above slot
                if maze[current_y - 1][current_x] == "x":
                    # Prints current maze condition and changes return val
                    return_val = self._continue_path(maze, current_x, current_y, "o")
                    # Moves current position one slot upwards
                    current_y -= 1

            # Continue if the program is still finding a path
            if return_val is True:
                # Creates the recursive
                self._maze_traversal(maze, current_x, current_y)

        except IndexError:
            pass

    def _print_maze(self, maze):
        """Prints the current state of the maze"""
        # Counters for the maze slots
        i = 0
        ii = 0

        # Print maze
        # Print spacing line
        print()
        # Separates the lines of the maze
        for line in maze:
            # Separates the characters of each line
            for char in maze[i]:
                # Prints each character
                print(maze[i][ii], end="")
                # Increases counter for the second list of maze
                ii += 1

            # Starts a new line of the maze
            print()
            # Increases counter for the first list of maze
            i += 1
            # Resets the counter for the second list of maze
            ii = 0

    def _continue_path(self, maze, current_x, current_y, slot_replacement):
        """Marks a change in the maze and prints it. Marks return value as True."""

        # Switches the current slot to either "x" or "o".
        maze[current_y][current_x] = slot_replacement
        # Prints updated maze
        self._print_maze(maze)

        # Sets return val to True to continue finding a path
        return_val = True

        return return_val
