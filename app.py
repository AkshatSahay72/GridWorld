import streamlit as st
import pickle
import time
from env import GridWorld

st.title("GridWorld RL Demo")

# Load model
with open("q_table.pkl", "rb") as f:
    q_table = pickle.load(f)

def get_q(state, action):
    return q_table.get((tuple(state), action), 0)

env = GridWorld()

if st.button("Run Agent"):
    state = env.reset()
    placeholder = st.empty()

    for step in range(20):
        grid = [["." for _ in range(env.size)] for _ in range(env.size)]

        for obs in env.obstacles:
            grid[obs[0]][obs[1]] = "X"

        grid[env.goal[0]][env.goal[1]] = "G"
        grid[env.agent_pos[0]][env.agent_pos[1]] = "A"

        html = f"<h3 style='text-align: center;'>Step {step}</h3>"
        html += f"<div style='display: grid; grid-template-columns: repeat({env.size}, 70px); gap: 10px; justify-content: center; align-items: center; margin: 20px auto; padding: 20px; background-color: #1E1E1E; border-radius: 15px; width: fit-content; box-shadow: 0 8px 16px rgba(0,0,0,0.5);'>"
        for row in grid:
            for cell in row:
                if cell == "A":
                    bg, icon = "linear-gradient(135deg, #11998E 0%, #38EF7D 100%)", "🤖"
                elif cell == "G":
                    bg, icon = "linear-gradient(135deg, #F2C94C 0%, #F2994A 100%)", "🏁"
                elif cell == "X":
                    bg, icon = "linear-gradient(135deg, #EB5757 0%, #000000 100%)", "🧱"
                else:
                    bg, icon = "#2C2C2C", ""
                html += f"<div style='width: 70px; height: 70px; background: {bg}; display: flex; align-items: center; justify-content: center; font-size: 36px; border-radius: 12px; box-shadow: inset 0 2px 4px rgba(255,255,255,0.1), 0 4px 8px rgba(0,0,0,0.3); transition: all 0.3s ease;'>{icon}</div>"
        html += "</div>"
        
        placeholder.markdown(html, unsafe_allow_html=True)

        action = max(range(4), key=lambda a: get_q(state, a))
        state, reward, done, _ = env.step(action)

        time.sleep(0.3)

        if done:
            st.success("Finished!")
            break