from dataclasses import dataclass


@dataclass(frozen=True)
class Action:
    action: any


@dataclass(frozen=True)
class State:
    id: any
    actions: tuple[Action]


@dataclass(frozen=True, slots=True)
class StateActionPair:
    state: State
    action: Action
