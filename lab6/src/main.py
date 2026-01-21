import minigrid
import gymnasium as gym
import matplotlib.pyplot as plt
from qlearning import QLearning
from state import Action, State


START_POS = (2, 2)
END_POS = (7, 7)

TRAIN_EPISODES = 2000
TRAINED_ATTEMPTS = 100

DEFAULT_LEARNING_RATE = 0.1
START_LEARNING_RATE = 10
END_LEARNING_RATE = 30
LEARNING_RATE_JUMP = 10

DEFAULT_EXPLORATION_RATE = 0.8
START_EXPLORATION_RATE = 60
END_EXPLORATION_RATE = 100
EXPLORATION_RATE_JUMP = 10

DEFAULT_DISCOUNT_FACTOR = 0.95
START_DISCOUNT_FACTOR = 91
END_DISCOUNT_FACTOR = 99
DISCOUNT_FACTOR_JUMP = 2


def get_state(observation, env) -> State:
    state = tuple(observation['image'].flatten())
    actions = tuple(Action(i) for i in range(env.action_space.n))

    return State(state, actions)


def run_episode(env, agent: QLearning, clear_qtable: bool = False, train: bool = True) -> int:
    observation, _ = env.reset()

    state = get_state(observation, env)
    agent.initialize(state, clear_qtable)

    done = False
    truncated = False

    total_reward = 0

    while not (done or truncated):
        action = agent.choose_action(state)
        next_obs, reward, done, truncated, _ = env.step(action.action)

        next_state = get_state(next_obs, env)

        if train:
            agent.learn(action, next_state, reward)

        state = next_state

        total_reward += reward

    return total_reward


def run_test(env, agent: QLearning, episodes: int, train: bool = True):
    rewards: list[int] = []

    for ep in range(episodes):
        if ep % 100 == 0:
            print(f'Episode: {ep + 1}')

        rewards.append(run_episode(env, agent, train=train))

    return rewards


env = gym.make("MiniGrid-FourRooms-v0", render_mode="rgb_array",
               agent_pos=START_POS, goal_pos=END_POS)

# Learning Rate
rewards_per_lr: list[list[int]] = []
lr_labels: list[str] = []

for learning_rate in range(START_LEARNING_RATE, END_LEARNING_RATE + 1, LEARNING_RATE_JUMP):
    print(f'LR: {learning_rate}/{END_LEARNING_RATE}')

    lr = learning_rate / 100

    agent = QLearning(lr, DEFAULT_EXPLORATION_RATE, DEFAULT_DISCOUNT_FACTOR)
    rewards_history = run_test(env, agent, TRAIN_EPISODES)

    rewards_per_lr.append(run_test(env, agent, TRAINED_ATTEMPTS, False))
    lr_labels.append(f'{learning_rate}%')

    plt.plot(rewards_history)
    plt.xlabel('Episode')
    plt.ylabel('Total Reward')
    plt.title(f'{learning_rate}% Learning rate training progress')

    plt.savefig(f'results/LR{learning_rate}.png')
    plt.clf()

plt.boxplot(rewards_per_lr, tick_labels=lr_labels)
plt.ylabel('Total Reward')
plt.title('Learning rate comparison')
plt.savefig('results/LR_Comparison.png')
plt.clf()

# Exploration Rate
rewards_per_er: list[list[int]] = []
er_labels: list[str] = []

for exploration_rate in range(START_EXPLORATION_RATE, END_EXPLORATION_RATE + 1, EXPLORATION_RATE_JUMP):
    print(f'ER: {exploration_rate}/{END_EXPLORATION_RATE}')

    er = exploration_rate / 100

    agent = QLearning(DEFAULT_LEARNING_RATE, er, DEFAULT_DISCOUNT_FACTOR)
    rewards_history = run_test(env, agent, TRAIN_EPISODES)

    rewards_per_er.append(run_test(env, agent, TRAINED_ATTEMPTS, False))
    er_labels.append(f'{exploration_rate}%')

    plt.plot(rewards_history)
    plt.xlabel('Episode')
    plt.ylabel('Total Reward')
    plt.title(f'{exploration_rate}% Exploration rate training progress')

    plt.savefig(f'results/ER{exploration_rate}.png')
    plt.clf()

plt.boxplot(rewards_per_er, tick_labels=er_labels)
plt.ylabel('Total Reward')
plt.title('Exploration rate comparison')
plt.savefig('results/ER_Comparison.png')
plt.clf()

# Discount Factor
rewards_per_df: list[list[int]] = []
df_labels: list[str] = []

for discount_factor in range(START_DISCOUNT_FACTOR, END_DISCOUNT_FACTOR + 1, DISCOUNT_FACTOR_JUMP):
    print(f'DF: {discount_factor}/{END_DISCOUNT_FACTOR}')

    df = discount_factor / 100

    agent = QLearning(DEFAULT_LEARNING_RATE, DEFAULT_EXPLORATION_RATE, df)
    rewards_history = run_test(env, agent, TRAIN_EPISODES)

    rewards_per_df.append(run_test(env, agent, TRAINED_ATTEMPTS, False))
    df_labels.append(f'{discount_factor}%')

    plt.plot(rewards_history)
    plt.xlabel('Episode')
    plt.ylabel('Total Reward')
    plt.title(f'{discount_factor}% Discount factor training progress')

    plt.savefig(f'results/DF{discount_factor}.png')
    plt.clf()

plt.boxplot(rewards_per_df, tick_labels=df_labels)
plt.ylabel('Total Reward')
plt.title('Discount factor comparison')
plt.savefig('results/DF_Comparison.png')
plt.clf()
