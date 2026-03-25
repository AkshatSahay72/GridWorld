from env import GridWorld
import pickle
import time

# Load trained model
with open("q_table.pkl", "rb") as f:
    q_table = pickle.load(f)

def get_q(state, action):
    return q_table.get((tuple(state), action), 0)

env = GridWorld()

state = env.reset()

print("\n--- TESTING ---")

for step in range(20):
    env.render()
    time.sleep(0.5)

    action = max(range(4), key=lambda a: get_q(state, a))

    state, reward, done, _ = env.step(action)

    if done:
        env.render()
        print("Finished!")
        break