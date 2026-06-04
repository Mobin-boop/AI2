import random

class LocalSearchBase:
    def __init__(self, world):
        self.world = world
        self.targets = self.world.get_targets()

    def evaluate(self, state):
        covered = set()
        for sx, sy in state:
            for tx, ty in self.targets:
                dist = abs(sx - tx) + abs(sy - ty)
                if dist <= self.world.sensor_range:
                    covered.add((tx, ty))   
                         
        uncovered_count = len(self.targets) - len(covered)
        cost = (uncovered_count * 50) + len(state)
        return cost

    def get_neighbor(self, state):
        neighbor = list(state)
        ops = []
        if len(neighbor) < self.world.max_sensors:
            ops.append('add')
        if len(neighbor) > 0:
            ops.append('remove')
            ops.append('move')
        if not ops:
            return neighbor
        op = random.choice(ops)
        if op == 'add':
            while True:
                nx = random.randint(0, self.world.rows - 1)
                ny = random.randint(0, self.world.cols - 1)
                if self.world.is_valid_position(nx, ny) and (nx, ny) not in neighbor:
                    neighbor.append((nx, ny))
                    break
            
        elif op == 'remove':
            idx = random.randint(0, len(neighbor) - 1)
            neighbor.pop(idx)
        elif op == 'move':
            idx = random.randint(0, len(neighbor) - 1)
            neighbor.pop(idx)
            while True:
                nx = random.randint(0, self.world.rows - 1)
                ny = random.randint(0, self.world.cols - 1)
                if self.world.is_valid_position(nx, ny) and (nx, ny) not in neighbor:
                    neighbor.append((nx, ny))
                    break
                
        return neighbor

    def initialize_state(self):
        state = []
        num_sensors = random.randint(1, self.world.max_sensors)
        while len(state) < num_sensors:
            nx = random.randint(0, self.world.rows - 1)
            ny = random.randint(0, self.world.cols - 1)
            if self.world.is_valid_position(nx, ny) and (nx, ny) not in state:
                state.append((nx, ny))
        return state