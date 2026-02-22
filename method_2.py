import numpy as np
import math
import random
import time

def get_conflicts(state):
    n = len(state)
    conflicts = 0
    for i in range(n):
        for j in range(i + 1, n):

            if state[i] == state[j] or abs(i - j) == abs(state[i] - state[j]):
                conflicts += 1
    return conflicts

def solve_simulated_annealing():
    n = 8

    current_state = list(range(n))
    random.shuffle(current_state)
    current_conflicts = get_conflicts(current_state)
    
    # Параметры отжига
    T = 1.0            
    T_min = 0.00001   
    alpha = 0.99      
    
    iterations = 0
    restarts = 0
    stuck_count = 0
    
    start_time = time.perf_counter()
    
    while current_conflicts > 0:
        iterations += 1

        row = random.randint(0, n - 1)
        old_col = current_state[row]
        

        row_evaluations = []
        for col in range(n):
            current_state[row] = col
            row_evaluations.append(get_conflicts(current_state))
        

        new_col = random.randint(0, n - 1)
        new_conflicts = row_evaluations[new_col]

        delta_e = new_conflicts - current_conflicts
        

        if delta_e < 0 or (T > 0 and random.random() < math.exp(-delta_e / T)):
            current_state[row] = new_col
            current_conflicts = new_conflicts
        else:
            current_state[row] = old_col 
            if delta_e > 0: stuck_count += 1
            
        T *= alpha 
        

        if T < T_min and current_conflicts > 0:
            random.shuffle(current_state)
            current_conflicts = get_conflicts(current_state)
            T = 1.0
            restarts += 1

    end_time = time.perf_counter()
    
    return {
        "time": end_time - start_time,
        "iterations": iterations,
        "restarts": restarts,
        "stuck_count": stuck_count,
        "memory": current_state.__sizeof__() + (8 * 8) 
    }

res2 = solve_simulated_annealing()
print(f"Результаты Метода 2:")
print(f"- Время: {res2['time']:.6f} сек")
print(f"- Количество итераций: {res2['iterations']}")
print(f"- Попаданий в локальный минимум: {res2['stuck_count']}")
