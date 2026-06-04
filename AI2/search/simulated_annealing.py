import math
import random
from search.local_search_base import LocalSearchBase

class SimulatedAnnealing(LocalSearchBase):
    def run(self, initial_state, max_iterations=800, initial_temp=50, cooling_rate=0.88):
        current_state = list(initial_state)
        current_cost = self.evaluate(current_state)
        best_state = list(current_state)
        best_cost = current_cost
        evaluations = []
        states_history = []
        temp = initial_temp
        no_improve = 0
        
        for i in range(max_iterations):
            evaluations.append(current_cost)
            states_history.append(list(current_state))
            neighbor = self.get_neighbor(current_state)
            neighbor_cost = self.evaluate(neighbor)
            delta_e = neighbor_cost - current_cost
            
            if delta_e < 0:
                current_state = list(neighbor)
                current_cost = neighbor_cost
                if current_cost < best_cost:
                    best_state = list(current_state)
                    best_cost = current_cost
                    no_improve = 0
                else:
                    no_improve += 1
            else:
                if random.random() < math.exp(-delta_e / temp):
                    current_state = list(neighbor)
                    current_cost = neighbor_cost
                no_improve += 1
            
            temp = temp * cooling_rate
            
            if temp < 0.001:
                temp = 0.001    
            if no_improve > 80:
                break
                
        return best_state, best_cost, evaluations, states_history