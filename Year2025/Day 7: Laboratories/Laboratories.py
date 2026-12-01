with open("/Users/qassimiikhlas/Documents/GitHub/adventofcodesolution/Year2025/Day 7: Laboratories/data.txt", "r") as file:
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
