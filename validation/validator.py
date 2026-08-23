from validation.result import ValidationResult


class FSMValidator:

    def validate(self, fsm):
        result = ValidationResult()

        states = fsm.states
        initial_state = fsm.initial_state
        initial_state_name = (
            initial_state.name
            if hasattr(initial_state, "name")
            else initial_state
        )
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
        elif initial_state_name not in states:
            result.add_error(
                f"Initial state '{initial_state_name}' does not exist."
            )

        # 4. Check transitions
        self._check_transitions(states, transitions, result)

        # 5. Check unreachable states
        if initial_state_name is not None and initial_state_name in states:
            self._check_unreachable_states(
                states,
                initial_state_name,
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

            source_name = (
                source.name
                if hasattr(source, "name")
                else source
            )

            target_name = (
                target.name
                if hasattr(target, "name")
                else target
            )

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
            if source_name and source_name not in states:
                result.add_error(
                    f"Transition references undefined state '{source_name}'."
                )

            if target_name and target_name not in states:
                result.add_error(
                    f"Transition references undefined state '{target_name}'."
                )

            # Check duplicate transitions
            transition_key = (source_name, target_name, event)

            if transition_key in seen_transitions:
                result.add_warning(
                    "Duplicate transition detected."
                )
            else:
                seen_transitions.add(transition_key)

            # Check self-loops
            if source_name and target_name and source_name == target_name:
                result.add_info(
                    f"State '{source_name}' contains a self-loop."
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
                source_name = (
                    transition.source.name
                    if hasattr(transition.source, "name")
                    else transition.source
                )

                target_name = (
                    transition.target.name
                    if hasattr(transition.target, "name")
                    else transition.target
                )

                if (
                    source_name == current_state
                    and target_name in states
                ):
                    queue.append(target_name)

        for state in states:
            if state not in reachable:
                result.add_warning(
                    f"State '{state}' is unreachable from the initial state."
                )