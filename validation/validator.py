from validation.result import ValidationResult


class FSMValidator:

    def validate(self, fsm):
        result = ValidationResult()

        states = fsm.states
        initial_state = fsm.initial_state
        transitions = fsm.transitions

        # 1. Check for empty FSM
        if not states:
            result.add_error("FSM contains no states.")
            return result

        # 2. Check for duplicate states
        self._check_duplicate_states(states, result)

        # 3. Check initial state
        if initial_state is None:
            result.add_error("Initial state has not been defined.")
        elif initial_state not in states:
            result.add_error(
                f"Initial state '{initial_state}' does not exist."
            )

        # 4. Check transitions
        self._check_transitions(states, transitions, result)

        # 5. Check unreachable states
        if initial_state is not None and initial_state in states:
            self._check_unreachable_states(
                states,
                initial_state,
                transitions,
                result
            )

        return result

    def _check_duplicate_states(self, states, result):
        seen = set()

        for state in states:
            if state in seen:
                result.add_error(
                    f"Duplicate state '{state}'."
                )
            else:
                seen.add(state)

    def _check_transitions(self, states, transitions, result):
        seen_transitions = set()

        for transition in transitions:

            source = transition.source
            target = transition.target
            event = transition.event

            # Check missing transition information
            if not source:
                result.add_error(
                    "Transition is missing a source state."
                )

            if not target:
                result.add_error(
                    "Transition is missing a destination state."
                )

            if not event:
                result.add_error(
                    "Transition is missing an event/message."
                )

            # Only check states if source and target exist
            if source and source not in states:
                result.add_error(
                    f"Transition references undefined state '{source}'."
                )

            if target and target not in states:
                result.add_error(
                    f"Transition references undefined state '{target}'."
                )

            # Check duplicate transitions
            transition_key = (source, target, event)

            if transition_key in seen_transitions:
                result.add_warning(
                    "Duplicate transition detected."
                )
            else:
                seen_transitions.add(transition_key)

            # Check self-loops
            if source and target and source == target:
                result.add_info(
                    f"State '{source}' contains a self-loop."
                )

    def _check_unreachable_states(
        self,
        states,
        initial_state,
        transitions,
        result
    ):
        reachable = set()
        queue = [initial_state]

        while queue:
            current_state = queue.pop(0)

            if current_state in reachable:
                continue

            reachable.add(current_state)

            for transition in transitions:
                if (
                    transition.source == current_state
                    and transition.target in states
                ):
                    queue.append(transition.target)

        for state in states:
            if state not in reachable:
                result.add_warning(
                    f"State '{state}' is unreachable from the initial state."
                )