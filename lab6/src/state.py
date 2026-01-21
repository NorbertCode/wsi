from dataclasses import dataclass


@dataclass
class Action:
    action: any


@dataclass
class State:
    actions: list[Action]


@dataclass(frozen=True, slots=True)
class StateActionPair:
    state: State
    action: Action
