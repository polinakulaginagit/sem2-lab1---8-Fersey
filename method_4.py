import time
import sys
import random

class QueenAgent:
    def __init__(self, row, n=8):
        self.row = row          
        self.col = random.randint(0, n - 1) 
        self.n = n
        self.messages_sent = 0

    def get_conflicts(self, other_agents):
        conflicts = 0
        for other in other_agents:
            if self.row != other.row:
                if self.col == other.col or \
                   abs(self.row - other.row) == abs(self.col - other.col):
                    conflicts += 1
        return conflicts

    def find_better_position(self, other_agents):
        best_col = self.col
        min_conflicts = self.get_conflicts(other_agents)
        
        for c in range(self.n):
            if c == self.col: continue
            self.messages_sent += 1 
            original_col = self.col
            self.col = c
            current_c = self.get_conflicts(other_agents)
            if current_c < min_conflicts:
                min_conflicts = current_c
                best_col = c
            self.col = original_col
        
        self.col = best_col
        return min_conflicts

def solve_mas():
    n = 8
    agents = [QueenAgent(i, n) for i in range(n)]
    total_messages = 0
    iterations = 0
    start_time = time.perf_counter()

    while True:
        iterations += 1
        total_conflicts = sum(a.get_conflicts(agents) for a in agents) // 2
        if total_conflicts == 0: break
        
        worst_agent = max(agents, key=lambda a: a.get_conflicts(agents))
        worst_agent.find_better_position(agents)
        
        if iterations > 1000: 
            for a in agents: a.col = random.randint(0, n-1)
            iterations = 0

    end_time = time.perf_counter()
    total_messages = sum(a.messages_sent for a in agents)
    
    return {
        "time": end_time - start_time,
        "iterations": iterations,
        "messages": total_messages,
        "memory": sum(sys.getsizeof(a) for a in agents) + sys.getsizeof(agents)
    }

res4 = solve_mas()
print(f"Результаты Метода 4 (МАТ):")
print(f"- Время: {res4['time']:.6f} сек")
print(f"- Всего циклов взаимодействия: {res4['iterations']}")
print(f"- Количество сообщений: {res4['messages']}")
print(f"- Память (для 8 объектов-агентов): {res4['memory']} байт")