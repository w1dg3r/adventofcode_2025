from typing import Any, Callable, List, Optional, TypeVar

T = TypeVar("T")

class InputParser:
    def __init__(self, file_path: str):
        self.file_path = file_path

    def read_raw(self) -> str:
        """Reads the entire file content as a string."""
        with open(self.file_path, 'r') as f:
            return f.read()

    def read_lines(self, parser: Callable[[str], T] = str) -> List[T]:
        """
        Reads the file line by line, applying a parser function to each line.
        Strips whitespace from the ends of lines before parsing.
        """
        with open(self.file_path, 'r') as f:
            return [parser(line.strip()) for line in f if line.strip()]

    def read_blocks(self, delimiter: str = "\n\n", parser: Optional[Callable[[str], T]] = None) -> List[T]:
        """
        Splits the file content into blocks based on a delimiter.
        Optionally applies a parser to each block.
        """
        content = self.read_raw()
        blocks = content.strip().split(delimiter)
        if parser:
            return [parser(block) for block in blocks]
        return blocks # type: ignore

    def read_grid(self, parser: Callable[[str], T] = str) -> List[List[T]]:
        """
        Reads the file as a 2D grid.
        Each line is a row, and each character (or parsed element) is a column.
        """
        lines = self.read_lines()
        return [[parser(char) for char in line] for line in lines]
