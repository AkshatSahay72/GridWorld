class GridWorld:
    def __init__(self):
        self.action_space = [0, 1, 2, 3]  # up, down, left, right
        self.size = 5
        self.agent_pos = [0, 0]
        self.goal = [2, 2]
        self.obstacles = [[1, 1], [1, 3], [3, 1], [4, 3], [0,2], [2, 1]]

    def reset(self):
        self.agent_pos = [0, 0]
        return self.get_observation()

    def step(self, action):

        if action == 0:
            self.agent_pos[0] -= 1
        elif action == 1:
            self.agent_pos[0] += 1
        elif action == 2:
            self.agent_pos[1] -= 1
        elif action == 3:
            self.agent_pos[1] += 1

        self.agent_pos[0] = max(0, min(self.size - 1, self.agent_pos[0]))
        self.agent_pos[1] = max(0, min(self.size - 1, self.agent_pos[1]))

        if self.agent_pos in self.obstacles:
            return self.get_observation(), -10, True, {}

        if self.agent_pos == self.goal:
            return self.get_observation(), 10, True, {}

        return self.get_observation(), -1, False, {}

    def render(self):
        grid = [["." for _ in range(self.size)] for _ in range(self.size)]

        for obs in self.obstacles:
            grid[obs[0]][obs[1]] = "X"

        grid[self.goal[0]][self.goal[1]] = "G"
        grid[self.agent_pos[0]][self.agent_pos[1]] = "A"

        for row in grid:
            print(" ".join(row))
        print()

    def get_observation(self):
        return tuple(self.agent_pos)