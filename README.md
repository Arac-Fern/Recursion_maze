# Assignment 2 - Recursion to solve a maze

## Author
Aracely F


## Description

You must write a program to traverse a 12 x 12 maze and find a successful path from a starting point to an exit. The user does not interact with the program other than to tell the program which maze to solve. The program runs on it's own to try and find the correct path through the maze. You are given a hard coded maze in the program as a 2d List (List of Lists), as well as some starting coordinates.

Each spot in the maze is represented by either a '#' or a '.' (dot). The #'s represent the walls of the maze, and the dots represent paths through the maze. Moves can be made only up, down, left, or right (not diagonally), one spot at a time, and only over paths (not into or across a wall).

The exit will be any spot that is on the outside of the maze. As your program attempts to find a path leading to the exit, it should place the character 'X' in each spot along the path. If a dead end is reached, your program should replace the X’s with 'O'. But, the spots with 'O' should be marked back to 'X' if these spots are part of a successful path leading to a final state.

The output of your program is the maze configuration after each move. In your testing, you may assume that each maze has a path from its starting point to its exit point. If there is no exit, you will arrive at the starting spot again. Because that is how recursion works.

In addition to solving the maze as is, I want you to also solve the transposition of the maze. There is a method stub in the main program for transposing the 2D array. This method is just that, a stub. You need to fill out the code to make that transpose method work. The program is already setup to solve both the original maze, and the transposed maze. Your program should be able to solve both of them without any issue.

There are already some comments in the code that should help you understand what needs to go where. You are not limited to the methods given to you. If you would like to add additional methods that you can call over and over again, that is fine. EX: `printMaze`.

You are required to use recursion to solve this problem.

Please remember to fill out this README file with the 3 missing pieces of relevant information.

Documentation should include the following for this, and all future assignments:
* Comments at the top of each file that you add source code to:
  * Your Name
  * Class
  * Date
* Commenting standards laid out in Assignment 1.
* I also want you to comment the recursive method you implement thoroughly to show me that you know what is going on inside your method. We are talking line by line explanation. So, very thoroughly.

I have included some pictures of sample output at various points of solving below. Note that you do NOT have to change colors, but, you should know how to do that now and it might make reading your output a little easier.

![CIS237 Assignment 2 Output 1](https://barnesbrothers.net/cis237/assignmentImages/cis237_assignment_2_st_output_1.png)
![CIS237 Assignment 2 Output 2](https://barnesbrothers.net/cis237/assignmentImages/cis237_assignment_2_st_output_2.png)
![CIS237 Assignment 2 Output 3](https://barnesbrothers.net/cis237/assignmentImages/cis237_assignment_2_st_output_3.png)

### Notes

It might be useful while developing this program to use a smaller sized maze, and then get it to work with the real ones.

Don't forget that you must have a base case for your recursive method or you will continue to get a stack overflow.

If you have no idea where to start, my suggestion would be to first make a method to print out the maze. Because if you can't see it, you will have a hard time doing anything else. You will have to print A LOT. So, a method for it makes sense.

Next I would change some locations in the maze to a different character and print. That way you can figure out what is the X and what is the Y coordinate.

From there, I highly encourage you to watch my video about the assignment as I try to give more help and hints in there.

## Grading
| Feature                   | Points |
|---------------------------|--------|
| Solve Maze 1              | 15     |
| Solve Maze 2              | 15     |
| Transpose Maze            | 10     |
| Used Recursion            | 10     |
| Places X's                | 10     |
| Places O's                | 10     |
| Prints Each Step          | 10     |
| Print Solved Result       | 5      |
| Document Recursive Method | 5      |
| Documentation             | 5      |
| README                    | 5      |
| **Total**                 | **100**|

## Outside Resources Used



## Known Problems, Issues, And/Or Errors in the Program
-- Does not print final slot of the maze.
-- Currently nothing done regarding the second maze.


