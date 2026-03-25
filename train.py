import random
from env import GridWorld

q_table = {}

def get_q(state, action):
    return q_table.get((tuple(state), action), 0)

def update_q(state, action, reward, next_state):
    alpha = 0.1
    gamma = 0.9

    max_future_q = max([get_q(next_state, a) for a in range(4)])
    current_q = get_q(state, action)

    new_q = current_q + alpha * (reward + gamma * max_future_q - current_q)
    q_table[(tuple(state), action)] = new_q


env = GridWorld()

for episode in range(200):
    state = env.reset()

    epsilon = max(0.1, 1 - episode / 200)

    for step in range(50):

        if random.random() < epsilon:
            action = random.randint(0, 3)
        else:
            action = max(range(4), key=lambda a: get_q(state, a))

        next_state, reward, done, _ = env.step(action)

        update_q(state, action, reward, next_state)

        state = next_state

        if done:
            break

print("Training done!")

# Save q_table (IMPORTANT for next file)
import pickle
with open("q_table.pkl", "wb") as f:
    pickle.dump(q_table, f)