from .state import State


class Transition:
    def __init__(self, source, target, event):
        if not isinstance(source, State):
            raise TypeError("Source must be a State object")

        if not isinstance(target, State):
            raise TypeError("Target must be a State object")

        self.source = source
        self.target = target
        self.event = event

    def __str__(self):
        return f"{self.source} --{self.event}--> {self.target}"