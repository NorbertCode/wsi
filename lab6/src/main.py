import minigrid
import gymnasium as gym
from qlearning import QLearning
from state import Action, State, StateActionPair


START_POS = (2, 2)
END_POS = (7, 7)

EPISODES = 2000


def get_state(observation, env) -> State:
    state = tuple(observation['image'].flatten())
    actions = tuple(range(env.action_space.n))

    return State(state, actions)


def run_episode(env, agent: QLearning, clear_qtable: bool = False, train: bool = True):
    observation, _ = env.reset()

    state = get_state(observation, env)
    agent.initialize(state, clear_qtable)

    done = False
    truncated = False

    while not (done or truncated):
        action = agent.choose_action(state)
        next_obs, reward, done, truncated, _ = env.step(action)

        next_state = get_state(next_obs, env)

        if train:
            agent.learn(action, next_state, reward)

        state = next_state


env = gym.make("MiniGrid-FourRooms-v0", render_mode="rgb_array",
               agent_pos=START_POS, goal_pos=END_POS)

agent = QLearning(
    learning_rate=0.1,
    exploration_rate=0.2,
    discount_factor=0.99,
)

for _ in range(EPISODES):
    run_episode(env, agent)
