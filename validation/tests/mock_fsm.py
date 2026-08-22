class MockTransition:
    def __init__(self, source=None, target=None, event=None):
        self.source = source
        self.target = target
        self.event = event


class MockFSM:
    def __init__(self, states=None, initial_state=None, transitions=None):
        self.states = states if states is not None else []
        self.initial_state = initial_state
        self.transitions = transitions if transitions is not None else []