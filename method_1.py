import time
import sys
from itertools import permutations

def check_diagonals(state):
    n = len(state)
    for i in range(n):
        for j in range(i + 1, n):
            if abs(i - j) == abs(state[i] - state[j]):
                return False
    return True

def solve_combinatorial():
    n = 8
    iterations = 0
    solutions = []
    
    start_time = time.perf_counter()
    

    for p in permutations(range(n)):
        iterations += 1
        if check_diagonals(p):
            solutions.append(p)

            
    end_time = time.perf_counter()
    
    return {
        "time": end_time - start_time,
        "iterations": iterations,
        "solutions_count": len(solutions),
        "memory": sys.getsizeof(solutions) + sys.getsizeof(list(range(n)))
    }

res = solve_combinatorial()
print(f"Результаты Метода 1:")
print(f"- Время: {res['time']:.6f} сек")
print(f"- Кол-во итераций: {res['iterations']}")
print(f"- Найдено решений: {res['solutions_count']}")
print(f"- Прим. использование памяти: {res['memory']} байт")