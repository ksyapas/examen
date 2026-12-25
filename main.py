# parser.add_argument("--values", type=int, nargs="+", required=True)
# parser.add_argument("--goals", type=int, nargs="+", required=True)
# parser.add_argument("--exact", action="store_true")

import argparse

def prefix_sums(values):
    sums = []
    total = 0
    for value in values:
        if value < 0:
            raise ValueError("Числа должны быть неотрицательными")
        total += value
        sums.append(total)
    return sums

def find_first(sums, goal):
    if goal <= 0:
        raise ValueError("Цель должна быть положительной")
    left = 0
    right = len(sums)
    while left < right:
        middle = (left + right) // 2
        if sums[middle] < goal:
            left = middle + 1
        else:
            right = middle
    if left == len(sums):
        return -1
    return left

def exact_count(sums, goal, start):
    if start == -1:
        return 0
    i = start
    while i < len(sums) and sums[i] == goal:
        i += 1
    return i - start

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--values", type=int, nargs="+", required=True)
    parser.add_argument("--goals", type=int, nargs="+", required=True)
    parser.add_argument("--exact", action="store_true")
    args = parser.parse_args()
    sums = prefix_sums(args.values)
    indices = []
    counts = []
    for goal in args.goals:
        start = find_first(sums, goal)
        indices.append(start)
        if args.exact:
            counts.append(exact_count(sums, goal, start))
    print(*sums)
    print(*indices)
    if args.exact:
        print(*counts)

if __name__ == "__main__":
    main()