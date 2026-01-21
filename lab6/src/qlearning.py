import random
from state import Action, State, StateActionPair


class QLearning:
    def __init__(self, learning_rate: float, exploration_rate: float,
                 discount_factor: float, decay_rate: float = 0.9,
                 min_exploration: float = 0.05):
        self._learning_rate = learning_rate
        self._exploration_rate = exploration_rate
        self._discount_factor = discount_factor
        self._decay_rate = decay_rate
        self._min_exploration = min_exploration

        self._current_state: State = None
        self._qtable: dict[StateActionPair, float] = {}

    def initialize(self, initial_state: State, clear_qtable: bool = False):
        self._current_state = initial_state

        if clear_qtable:
            self._qtable.clear()

    def choose_action(self, state: State, explore: bool = True) -> Action:
        if explore and random.random() <= self._exploration_rate:
            return random.choice(state.actions)

        best_sap: StateActionPair = None

        for action in state.actions:
            sap = StateActionPair(state, action)

            if best_sap is None or self._get_q_value(sap) > self._get_q_value(best_sap):
                best_sap = sap

        return best_sap.action

    def learn(self, performed_action: Action, next_state: State, reward: float):
        current_sap = StateActionPair(self._current_state, performed_action)
        q_value = self._get_q_value(current_sap)

        next_sap = StateActionPair(next_state, self.choose_action(next_state, False))
        next_q_value = self._get_q_value(next_sap)

        q_value += self._learning_rate * (reward + (self._discount_factor * next_q_value) - q_value)
        self._qtable[current_sap] = q_value

        self._current_state = next_state

        self._decay_exploration()

    def _decay_exploration(self):
        self._exploration_rate = max(
            self._min_exploration,
            self._exploration_rate * self._decay_rate
        )

    def _get_q_value(self, state_action_pair: StateActionPair) -> float:
        if state_action_pair not in self._qtable:
            self._qtable[state_action_pair] = 1

        return self._qtable[state_action_pair]
