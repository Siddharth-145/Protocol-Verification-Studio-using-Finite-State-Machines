from .state import State
from .transition import Transition


class FSM:
    def __init__(self, name):
        self.name = name
        self.states = {}
        self.transitions = []
        self.initial_state = None

    def add_state(self, name):
        if name in self.states:
            raise ValueError(f"State '{name}' already exists")

        state = State(name)
        self.states[name] = state
        return state

    def set_initial_state(self, state):
        if not isinstance(state, State):
            raise TypeError("Initial state must be a State object")

        if state.name not in self.states:
            raise ValueError(
                f"State '{state.name}' does not belong to this FSM"
            )

        self.initial_state = state
        
    def add_transition(self, source, target, event):
        if not isinstance(source, State):
            raise TypeError("Source must be a State object")

        if not isinstance(target, State):
            raise TypeError("Target must be a State object")

        if source.name not in self.states:
            raise ValueError(
                f"Source state '{source.name}' does not belong to this FSM"
            )

        if target.name not in self.states:
            raise ValueError(
                f"Target state '{target.name}' does not belong to this FSM"
            )

        transition = Transition(source, target, event)
        self.transitions.append(transition)

        return transition
    def get_state(self, name):
        return self.states.get(name)

    def get_transitions(self):
        return self.transitions     
    
    def remove_transition(self, transition):
        if transition not in self.transitions:
            raise ValueError("Transition does not belong to this FSM")

        self.transitions.remove(transition)
        
    def remove_state(self, name):
        if name not in self.states:
            raise ValueError(f"State '{name}' does not exist")

        state = self.states[name]

        if self.initial_state == state:
            self.initial_state = None

        self.transitions = [
            transition
            for transition in self.transitions
            if transition.source != state and transition.target != state
        ]

        del self.states[name]