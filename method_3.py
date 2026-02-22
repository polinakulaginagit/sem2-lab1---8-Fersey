import time
import sys

def is_safe(board, row, col):
    for i in range(row):
        if board[i] == col or \
           abs(board[i] - col) == abs(i - row):
            return False
    return True

def solve_recursive_util(board, row, stats):
    stats['iterations'] += 1
    stats['max_depth'] = max(stats['max_depth'], row)
    
    if row == 8:
        return True 

    for col in range(8):
        if is_safe(board, row, col):
            board[row] = col
            if solve_recursive_util(board, row + 1, stats):
                return True

            stats['backtracks'] += 1
            board[row] = -1
    return False

def solve_backtracking():
    board = [-1] * 8
    stats = {
        'iterations': 0,
        'max_depth': 0,
        'backtracks': 0
    }
    
    start_time = time.perf_counter()
    solve_recursive_util(board, 0, stats)
    end_time = time.perf_counter()
    
    return {
        "time": end_time - start_time,
        "iterations": stats['iterations'],
        "backtracks": stats['backtracks'],
        "max_depth": stats['max_depth'],
        "memory": sys.getsizeof(board) + (stats['max_depth'] * 24) 
    }


res3 = solve_backtracking()
print(f"Результаты Метода 3:")
print(f"- Время: {res3['time']:.6f} сек")
print(f"- Всего итераций: {res3['iterations']}")
print(f"- Количество откатов: {res3['backtracks']}")
print(f"- Пиковая глубина стека: {res3['max_depth']}")
print(f"- Память (стек + данные): {res3['memory']} байт")