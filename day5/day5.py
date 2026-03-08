

def read_input(filename='input.txt'):
    with open(filename) as fh:
        file = fh.read()

    # Split by full whitespace lines
    sections = [[s.strip() for s in section.split('\n')] for section in file.split('\n\n') if section.strip()]
    return sections

def build_dict(rules):
    from collections import defaultdict
    d = defaultdict(list)
    for i in rules:
        first, second = int(i.split('|')[0]), int(i.split('|')[1])
        d[first].append(second)
    return d

def pages_yielder(pages):
    for line in pages:
        pages_lst = list(map(int, line.split(',')))
        yield pages_lst

def lookup_dict(n, post_n):
    numbers_rules = rules_d[n] # numbers that should go after n
    if all(i in numbers_rules for i in post_n):
        return True
    else:
        return False

def get_sum_of_mid_numbers(out_pages):
    return sum(list(map(lambda i: i[int(len(i)/2)], out_pages)))

def part_1():
    inp = read_input()
    rules = inp[0]
    pages = inp[1]
    global rules_d; rules_d = build_dict(rules)

    output_pages = []

    for page_lst in pages_yielder(pages):
        # print(page_lst)
        for idx, n in enumerate(page_lst):
            if idx == 0:
                pre_number = []
            else:
                pre_number = page_lst[:idx]
            post_number = page_lst[idx+1:]

            res = lookup_dict(n, post_number)
            if res:
                continue
            else:
                break
        
        if res:
            output_pages.append(page_lst)
    
    return get_sum_of_mid_numbers(output_pages)

def part_2():
    inp = read_input()
    rules = inp[0]
    pages = inp[1]
    global rules_d; rules_d = build_dict(rules)

    incorrect_pages = []
    output_pages = []

    # get incorrect pages
    for page_lst in pages_yielder(pages):
        for idx, n in enumerate(page_lst):
            post_number = page_lst[idx+1:]

            res = lookup_dict(n, post_number)
            if res:
                continue
            else:
                break
        if res is False:
            incorrect_pages.append(page_lst)

    # reorder and sum
    for page_lst in incorrect_pages:
        print(page_lst)
        for idx in range(len(page_lst)):
            restart_while = True
            while True and restart_while:
                post_nums = page_lst[idx+1:]

                for idx2, l in enumerate(post_nums):
                    print(l)
                    if l not in rules_d[page_lst[idx]]:
                        misplaced_n = page_lst.pop(idx2 + 1) # +1 because we are popping from the original list
                        page_lst.insert(idx, misplaced_n)
                        breakpoint()

                        break

                else:
                    restart_while = False   

            res = lookup_dict(page_lst[idx], page_lst[idx+1:])
            if res:
                output_pages.append(page_lst)
            else:
                breakpoint()
    
    return get_sum_of_mid_numbers(output_pages)
        

if __name__ == "__main__":
    # print(part_1())
    print(part_2())