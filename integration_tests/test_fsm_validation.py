from model.fsm import FSM
from validation.validator import FSMValidator


def test_valid_fsm():
    fsm = FSM("Client")

    idle = fsm.add_state("IDLE")
    waiting = fsm.add_state("WAITING")

    fsm.set_initial_state(idle)
    fsm.add_transition(idle, waiting, "REQUEST")

    result = FSMValidator().validate(fsm)

    assert result.is_valid
    assert result.errors == []
    assert result.warnings == []
    assert result.info == []


def test_unreachable_state():
    fsm = FSM("BrokenProtocol")

    a = fsm.add_state("A")
    b = fsm.add_state("B")
    c = fsm.add_state("C")

    fsm.set_initial_state(a)
    fsm.add_transition(a, b, "GO")

    result = FSMValidator().validate(fsm)

    assert result.is_valid
    assert result.errors == []
    assert "State 'C' is unreachable from the initial state." in result.warnings


def test_undefined_transition_state():
    fsm = FSM("BrokenProtocol")

    a = fsm.add_state("A")
    b = fsm.add_state("B")

    fsm.set_initial_state(a)
    fsm.add_transition(a, b, "GO")

    # Create an invalid transition manually using a state
    # that does not belong to this FSM.
    from model.state import State
    from model.transition import Transition

    external_state = State("D")

    fsm.transitions.append(
        Transition(b, external_state, "NEXT")
    )

    result = FSMValidator().validate(fsm)

    assert not result.is_valid
    assert "Transition references undefined state 'D'." in result.errors


def test_self_loop():
    fsm = FSM("RetryProtocol")

    a = fsm.add_state("A")

    fsm.set_initial_state(a)
    fsm.add_transition(a, a, "RETRY")

    result = FSMValidator().validate(fsm)

    assert result.is_valid
    assert result.errors == []
    assert result.warnings == []
    assert "State 'A' contains a self-loop." in result.info


def test_duplicate_transition():
    fsm = FSM("DuplicateProtocol")

    a = fsm.add_state("A")
    b = fsm.add_state("B")

    fsm.set_initial_state(a)

    fsm.add_transition(a, b, "GO")
    fsm.add_transition(a, b, "GO")

    result = FSMValidator().validate(fsm)

    assert result.is_valid
    assert result.errors == []
    assert "Duplicate transition detected." in result.warnings


def test_missing_initial_state():
    fsm = FSM("NoInitialState")

    a = fsm.add_state("A")
    b = fsm.add_state("B")

    fsm.add_transition(a, b, "GO")

    result = FSMValidator().validate(fsm)

    assert not result.is_valid
    assert "Initial state has not been defined." in result.errors