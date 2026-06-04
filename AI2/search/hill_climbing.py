from search.local_search_base import LocalSearchBase

class HillClimbing(LocalSearchBase):
    def run(self, initial_state, max_iterations=600):
        current_state = list(initial_state)
        current_cost = self.evaluate(current_state)
        best_state = list(current_state)
        best_cost = current_cost
        evaluations = []
        states_history = []
        no_improve = 0
        
        
        for i in range(max_iterations):
            evaluations.append(current_cost)
            states_history.append(list(current_state))    
            neighbor = self.get_neighbor(current_state)
            neighbor_cost = self.evaluate(neighbor)
    
            if neighbor_cost <= current_cost:
                current_state = list(neighbor)
                current_cost = neighbor_cost
                
                if current_cost < best_cost:
                    best_state = list(current_state)
                    best_cost = current_cost
                    no_improve = 0
                else:
                    no_improve += 1
            else:
                no_improve += 1
                
            if no_improve > 50:
                break
                
        return best_state, best_cost, evaluations, states_history