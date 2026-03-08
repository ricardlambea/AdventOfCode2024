
def read_input(file):
    with open(file) as fh:
        for line in fh:
            line = line.strip()
            line = line.split(': ')
            test = line[0]
            values = list(map(int, line[1].strip().split(' ')))

            yield test, values

def part_1():
    for test, values in read_input():
        results = []
        start = values[0]

        for i in values[1:]:
            