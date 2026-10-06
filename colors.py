"""Console Color Helpers"""

# Aracely F
# CIS 226
# Oct. 6, 2026

# Standard library imports
import os


os.system("")  # Required to get the terminal to ALWAYS show colors instead of raw escape codes.


# Decorator to convert Style class to a Singleton
def singleton(cls):
    """Singleton function"""
    return cls()


# Class of different Styles
@singleton
class Style:
    """Contains constants for colors"""

    BLACK = "\033[30m"
    RED = "\033[31m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    BLUE = "\033[34m"
    MAGENTA = "\033[35m"
    CYAN = "\033[36m"
    WHITE = "\033[37m"
    UNDERLINE = "\033[4m"
    RESET = "\033[0m"
    CLEAR = "\033[H\033[2J"

    def __getattribute__(self, name):
        """Override default dunder method"""
        value = super().__getattribute__(name)
        print(value, end="")
        return value


def print_x():
    """Prints colored x to terminal"""
    Style.GREEN
    print("x", end="")
    Style.RESET


def print_o():
    """Prints colored o to terminal"""
    Style.RED
    print("o", end="")
    Style.RESET
