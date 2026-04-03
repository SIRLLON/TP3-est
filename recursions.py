import math
import os

def mult(x, y):
    if y == 0:
        return 0
    return x + mult(x, y - 1)

def factor(x, lowest=2):
    if x <= 1:
        return []
    for i in range(lowest, int(math.isqrt(x)) + 1):
        if x % i == 0:
            return [i] + factor(x // i, i)
    return [x]

def power(x, y):
    if y == 0:
        return 1
    if y == 1:
        return x
    if y < 0:
        return 1 / power(x, -y)
    return x * power(x, y - 1)

def list_dir(path, level=0):
    try:
        for item in os.listdir(path):
            print("  " * level + "|-- " + item)
            full_path = os.path.join(path, item)
            if os.path.isdir(full_path):
                list_dir(full_path, level + 1)
    except PermissionError:
        pass

def teams(candidates, k, current="", index=0):
    if k == 0:
        return [current.strip()]
    if index == len(candidates):
        return []
    
    with_current = teams(candidates, k - 1, current + candidates[index] + " ", index + 1)
    without_current = teams(candidates, k, current, index + 1)
    
    return with_current + without_current

def knapsack(target, weights, index=0, current_combo=None):
    if current_combo is None:
        current_combo = []
    if target == 0:
        return [current_combo]
    if target < 0 or index == len(weights):
        return []

    include = knapsack(target - weights[index], weights, index + 1, current_combo + [weights[index]])
    exclude = knapsack(target, weights, index + 1, current_combo)
    
    return include + exclude

def knapsack_memo(target, weights, index=0, memo=None):
    if memo is None:
        memo = {}
    
    state = (target, index)
    if state in memo:
        return memo[state]

    if target == 0:
        return [[]]
    if target < 0 or index == len(weights):
        return []

    include = knapsack_memo(target - weights[index], weights, index + 1, memo)
    include_combos = [[weights[index]] + combo for combo in include]
    
    exclude_combos = knapsack_memo(target, weights, index + 1, memo)
    
    memo[state] = include_combos + exclude_combos
    return memo[state]