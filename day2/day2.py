
"""
Return 1 means return an error;
return 0 means return it's safe.
"""


import copy

def valid_diff_errors(i, next_i):
    """Return the value of the error if any."""
    abs_diff = abs(int(i) - int(next_i))
    if abs_diff < 1 or abs_diff > 3:
        return 1
    elif abs_diff >= 1 and abs_diff <= 3:
        return  0
    
def tendency_errors(c_tend, last_tend):
    if last_tend is None:
        if c_tend == 'same':
            return 1
        else:
            return 0
    
    else:
        if c_tend == last_tend:
            if c_tend == 'same':
                return 1
            elif (c_tend == 'up' or c_tend == 'down'):
                return 0
        else:
            return 1

def safety_check(line):
    max_n = len(line)
    error_counter = 0
    last_tend = None
    tendency = None

    for n in range(max_n-1):
        c_i = line[n]
        next_i = line[n+1]
        print(c_i, next_i)

        # check limit is valid
        error_counter += valid_diff_errors(c_i, next_i)
        print('valid diff', error_counter)

        diff = int(c_i) - int(next_i)
        if diff < 0:
            tendency = 'up'
        elif diff > 0:
            tendency = 'down'
        else:
            tendency = 'same'
        
        print(last_tend, tendency)

        error_counter += tendency_errors(tendency, last_tend)
        print('valid tendency', error_counter)
        
        last_tend = tendency # update last tendency
        print('----------')
    if error_counter > 0:
        return 0
    else: 
        return 1
    

def safety_check_2(line,):
    max_n = len(line)
    error_counter = 0
    last_tend = None
    tendency = None
    print(line)

    for n in range(max_n-1):
        c_i = line[n]
        next_i = line[n+1]
        # print(c_i, next_i)

        # check limit is valid
        error_counter += valid_diff_errors(c_i, next_i)
        print('valid diff', valid_diff_errors(c_i, next_i))

        if valid_diff_errors(c_i, next_i) == 1:
            continue

        diff = int(c_i) - int(next_i)
        if diff < 0:
            tendency = 'up'
        elif diff > 0:
            tendency = 'down'
        else:
            tendency = 'same'
        
        # print(last_tend, tendency)

        error_counter += tendency_errors(tendency, last_tend)
        print('valid tendency', tendency_errors(tendency, last_tend))
        
        last_tend = tendency # update last tendency
        
        # print('----------')

    if error_counter == 0:
        return 1
    else:
        return 0


def part_1(input_file="input.txt"):
    safe_counter = 0
    with open(input_file) as fh:
        for line in fh:
            line = line.split()
            print(line)
            safe_counter += safety_check(line)
    return safe_counter

def part_2(input_file="input.txt"):
    safe_counter = 0
    with open(input_file) as fh:
        for line in fh:
            line = line.split()
            res = safety_check_2(line)

            if res == 1:
                safe_counter += 1
            elif res == 0:
                for idx in range(len(line)):
                    new_line = copy.deepcopy(line)
                    new_line.pop(idx)
                    res = safety_check_2(new_line)
                    if res == 0:
                        continue
                    else:
                        safe_counter += 1
                        break
            elif res is None:
                continue
            print("Safecount:", safe_counter)
            
    return safe_counter


if __name__ == "__main__":
    print(f"Part 1: {part_1()}")
    print(f"Part 2: {part_2()}")

