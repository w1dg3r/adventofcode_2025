from aoc_engine import InputParser
import os

def test_engine():
    # Path to the sample file
    sample_file = os.path.join(os.path.dirname(__file__), 'sample_texts', 'input1_test.txt')
    
    print(f"Testing with file: {sample_file}")
    parser = InputParser(sample_file)

    # Test read_raw
    print("\n--- Testing read_raw ---")
    raw_content = parser.read_raw()
    print(f"Raw content length: {len(raw_content)}")
    print(f"First 20 chars: {raw_content[:20]!r}")

    # Test read_lines
    print("\n--- Testing read_lines ---")
    lines = parser.read_lines()
    print(f"Number of lines: {len(lines)}")
    print(f"First 3 lines: {lines[:3]}")

    # Test read_lines with parser
    print("\n--- Testing read_lines with custom parser ---")
    def parse_instruction(line):
        return (line[0], int(line[1:]))
    
    parsed_lines = parser.read_lines(parser=parse_instruction)
    print(f"First 3 parsed lines: {parsed_lines[:3]}")

    # Test read_grid (treating lines as grid rows)
    print("\n--- Testing read_grid ---")
    grid = parser.read_grid()
    print(f"Grid dimensions: {len(grid)}x{len(grid[0])}")
    print(f"First row: {grid[0]}")

    # Test read_blocks
    print("\n--- Testing read_blocks ---")
    block_content = "Block 1 Line 1\nBlock 1 Line 2\n\nBlock 2 Line 1\nBlock 2 Line 2"
    block_file = "temp_blocks.txt"
    with open(block_file, "w") as f:
        f.write(block_content)
    
    try:
        block_parser = InputParser(block_file)
        blocks = block_parser.read_blocks()
        print(f"Number of blocks: {len(blocks)}")
        print(f"First block:\n{blocks[0]}")
    finally:
        if os.path.exists(block_file):
            os.remove(block_file)

if __name__ == "__main__":
    test_engine()
