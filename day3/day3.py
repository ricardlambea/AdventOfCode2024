
test = "xmul(2,4)&mul[3,7]!^don't()_mul(5,5)+mul(32,64](mul(11,8)undo()?mul(8,5))"

def read_input(file="input_day3.txt"):
    with open(file) as fh:
        i = [f.strip() for f in fh]
        return "".join(i)
        
def main_1():
    import re

    p = re.compile(r"mul\(\d+,\d+\)")
    match = re.findall(p, read_input())
    res = 0

    for s in match:
        nums = s.lstrip('mul(').rstrip(')').split(',')
        x = nums[0]
        y = nums[1]
        res += int(x) * int(y)
    return res

def read_input2(file="input_day3.txt"):
    splits = []
    with open(file) as fh:
        i = [f.strip() for f in fh]
        i = "".join(i)
        do_split = i.split('do()')
        for i in do_split:
            dont_split = i.split("don't()")
            splits.append(dont_split[0])
        return splits

def main_2():

    import re

    p = re.compile(r"mul\(\d+,\d+\)")
    input_lst = read_input2()
    res = 0

    for do_split in input_lst:
        match = re.findall(p, do_split)

        for s in match:
            nums = s.lstrip('mul(').rstrip(')').split(',')
            x = nums[0]
            y = nums[1]
            res += int(x) * int(y)
    return res


if __name__ == "__main__":
    print(main_1())
    print(main_2())
