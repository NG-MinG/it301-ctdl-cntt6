def sum_to(n):
    if n <= 0:
        return 0
    return n + sum_to(n - 1)

def sum_arr(arr, index = 0):

  if index < 0: return 0
  if index >= len(arr): return 0

  return arr[index] + sum_arr(arr, index + 1)

def reverse_str(str, index = 0):
  if index >= len(str): return ""
  return reverse_str(str, index + 1) + str[index]

def fib(n):
  if n <= 1: return 1
  
  return fib(n-1) + fib(n-2)

def fib_optimized(n, memo={}):
  if n <= 1: return 1
  
  if n not in memo:
    memo[n] = fib_optimized(n-1, memo) + fib_optimized(n-2, memo)
  
  return memo[n]
