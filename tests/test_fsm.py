from model.fsm import FSM


def test_fsm_creation():
    fsm = FSM("Client")

    assert fsm.name == "Client"
    assert fsm.states == {}
    assert fsm.transitions == []
    assert fsm.initial_state is None


def test_add_states():
    fsm = FSM("Client")

    idle = fsm.add_state("IDLE")
    waiting = fsm.add_state("WAITING")

    assert idle.name == "IDLE"
    assert waiting.name == "WAITING"
    assert len(fsm.states) == 2


def test_duplicate_state():
    fsm = FSM("Client")

    fsm.add_state("IDLE")

    try:
        fsm.add_state("IDLE")
        assert False
    except ValueError:
        assert True


def test_initial_state():
    fsm = FSM("Client")

    idle = fsm.add_state("IDLE")
    fsm.set_initial_state(idle)

    assert fsm.initial_state == idle


def test_add_transition():
    fsm = FSM("Client")

    idle = fsm.add_state("IDLE")
    waiting = fsm.add_state("WAITING")

    transition = fsm.add_transition(
        idle,
        waiting,
        "REQUEST"
    )

    assert transition.source == idle
    assert transition.target == waiting
    assert transition.event == "REQUEST"
    assert len(fsm.transitions) == 1


def test_get_state():
    fsm = FSM("Client")

    fsm.add_state("IDLE")
    fsm.add_state("WAITING")

    assert fsm.get_state("IDLE") is not None
    assert fsm.get_state("WAITING") is not None
    assert fsm.get_state("UNKNOWN") is None


def test_remove_transition():
    fsm = FSM("Client")

    idle = fsm.add_state("IDLE")
    waiting = fsm.add_state("WAITING")

    transition = fsm.add_transition(
        idle,
        waiting,
        "REQUEST"
    )

    fsm.remove_transition(transition)

    assert len(fsm.transitions) == 0


def test_remove_state():
    fsm = FSM("Client")

    idle = fsm.add_state("IDLE")
    waiting = fsm.add_state("WAITING")
    connected = fsm.add_state("CONNECTED")

    fsm.set_initial_state(idle)

    fsm.add_transition(idle, waiting, "REQUEST")
    fsm.add_transition(waiting, connected, "ACK")

    fsm.remove_state("WAITING")

    assert "WAITING" not in fsm.states
    assert len(fsm.transitions) == 0
    assert fsm.initial_state == idle
    
def test_invalid_initial_state():
    fsm = FSM("Client")

    idle = fsm.add_state("IDLE")

    try:
        fsm.set_initial_state("IDLE")
        assert False
    except TypeError:
        assert True


def test_transition_with_external_state():
    fsm = FSM("Client")
    other_fsm = FSM("Other")

    idle = fsm.add_state("IDLE")
    external = other_fsm.add_state("EXTERNAL")

    try:
        fsm.add_transition(idle, external, "REQUEST")
        assert False
    except ValueError:
        assert True


def test_remove_nonexistent_state():
    fsm = FSM("Client")

    try:
        fsm.remove_state("UNKNOWN")
        assert False
    except ValueError:
        assert True


def test_remove_nonexistent_transition():
    fsm = FSM("Client")

    idle = fsm.add_state("IDLE")
    waiting = fsm.add_state("WAITING")

    transition = fsm.add_transition(
        idle,
        waiting,
        "REQUEST"
    )

    fsm.remove_transition(transition)

    try:
        fsm.remove_transition(transition)
        assert False
    except ValueError:
        assert True