from pathlib import Path
import sys


input_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("data.txt")

with input_path.open(encoding="utf-8") as file:
    lines = file.read().splitlines()
    matrix = [line.split() for line in lines]
    for i, row in enumerate(matrix):
        for j, element in enumerate(row):
            print(f"matrix[{i}][{j}] = {element}")
            if matrix[i][j]=='S' :
                numberofI +=1
                i+=1
            if matrix[i][j]=='^' :
                if matrix[i][j-1]=='.' and matrix[i][j+1]=='.' :
                    numberofI +=1
