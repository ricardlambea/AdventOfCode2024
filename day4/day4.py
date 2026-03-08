import pprint


test = """MMMSXXMASM
MSAMXMSMSA
AMXSXMAAMM
MSAMASMSMX
XMASAMXAMM
XXAMMXXAMA
SMSMSASXSS
SAXAMASAAA
MAMMMXMMMM
MXMXAXMASX
"""


up = [(0,0), (-1, 0), (-2, 0), (-3,0)]
down = [(0,0), (1,0),(2,0), (3,0)]
left = [(0,0), (0,-1), (0,-2), (0,-3)]
right = [(0,0), (0,1), (0,2), (0,3)]
d1 = [(0,0), (-1,-1), (-2, -2), (-3, -3)]
d2 = [(0,0), (-1, 1), (-2, 2), (-3, 3)]
d3  = [(0,0), (1,1), (2,2), (3,3)]
d4 = [(0,0), (1,-1), (2,-2), (3,-3)]

directions = [up, down, left, right, d1, d2, d3, d4]
all_indexs= []

def read_input():
    with open('input.txt') as fh:
        file = [f.strip() for f in fh]
    i = [[char for char in line] for line in file]
    # pprint.pprint(i)
    return i

def read_test():
    i = [[k for k in j] for j in test.split()]
    return i

def searcher(matrix, c_x, c_y):
    matches = 0
    if matrix[c_x][c_y] not in ['X', 'S']:
        return 0

    for d in directions:
        word = ''
        indexs=[]
        try:
            for x, y in d:
                if c_x < 3 and x < 0:
                    continue
                elif c_y < 3 and y < 0:
                    continue
                letter = matrix[c_x + x][c_y + y]
                indexs.append((c_x + x, c_y + y))
                word += letter
            
            if len(word) < 4:
                continue

            if word != 'XMAS' and word != 'SAMX':
                continue
            else:
                if word == 'XMAS' or word == 'SAMX':
                    indexs_normal = indexs
                    indexs_backwrd = indexs[::-1]

                    if indexs_normal not in all_indexs and indexs_backwrd not in all_indexs:
                        matches += 1
                        all_indexs.append(indexs_normal)
                        all_indexs.append(indexs_backwrd)
            
        except Exception as e:
            continue
    
    return matches

def searcher_2(matrix, x, y):
    diagonals = [((-1,-1), (1,1)), ((1,-1), (-1,1))]
    words = []

    for d in diagonals:
        word = ''
        for idx, coords in enumerate(d):
            letter = ''
            letter = matrix[x + coords[0]][y + coords[1]]
            word += letter
            if idx == 0:
                word += 'A'
        words.append(word)
    
    import re
    if all(re.match(r'SAM|MAS', word) for word in words):
        return 1
    else:
        return 0

def part_1():
    matrix = read_input()
    counter = 0

    for i, line in enumerate(matrix):
        for j, col in enumerate(line):
            counter += searcher(matrix, i, j)

    return counter


def part_2():
    matrix = read_input()
    counter = 0

    for i, line in enumerate(matrix):
        if i == 0 or i == len(matrix)-1:
            continue
        for j, col in enumerate(line):
            if j == 0 or j == len(line)-1:
                continue
            if matrix[i][j] != 'A':
                continue

            counter += searcher_2(matrix, i, j)
    return counter


if __name__ == "__main__":
    print(part_1())

    print(part_2())
    
    # # Print in lower case the matches found
    # m = read_test()
    # for l in all_indexs:
    #     for x,y in l:
    #         m[x][y]=m[x][y].lower()
    # pprint.pprint(m)