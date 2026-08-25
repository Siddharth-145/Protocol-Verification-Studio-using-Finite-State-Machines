import streamlit as st
import graphviz

from model.fsm import FSM
from validation.validator import FSMValidator


# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="Protocol Verification Studio",
    page_icon="🔍",
    layout="wide"
)


# ==================================================
# SESSION STATE
# ==================================================

if "fsm" not in st.session_state:
    st.session_state.fsm = FSM("Untitled Protocol")

if "validation_result" not in st.session_state:
    st.session_state.validation_result = None

fsm = st.session_state.fsm


# ==================================================
# HEADER
# ==================================================

st.title("🔍 Protocol Verification Studio")

st.caption(
    "Design, model, and verify communication protocols "
    "using Finite State Machines."
)

st.divider()


# ==================================================
# PROTOCOL CONFIGURATION
# ==================================================

st.header("📋 Protocol Configuration")

protocol_name = st.text_input(
    "Protocol / FSM Name",
    value=fsm.name
)

if protocol_name.strip():
    fsm.name = protocol_name.strip()


# ==================================================
# STATE DESIGNER
# ==================================================

st.header("⚙️ State Designer")

col1, col2 = st.columns([3, 1])

with col1:
    state_name = st.text_input(
        "State Name",
        placeholder="Example: IDLE",
        key="state_name"
    )

with col2:
    st.write("")
    add_state = st.button(
        "➕ Add State",
        use_container_width=True
    )


if add_state:

    state_name = state_name.strip()

    if not state_name:
        st.error("State name cannot be empty.")

    elif state_name in fsm.states:
        st.warning(
            f"State '{state_name}' already exists."
        )

    else:
        fsm.add_state(state_name)

        st.success(
            f"State '{state_name}' added successfully."
        )


# ==================================================
# CURRENT STATES
# ==================================================

st.subheader("Current States")

if fsm.states:

    for state in fsm.states.values():

        if (
            fsm.initial_state is not None
            and state == fsm.initial_state
        ):
            st.write(
                f"🟢 **{state.name}** — Initial State"
            )
        else:
            st.write(
                f"⚪ {state.name}"
            )

else:

    st.info(
        "No states have been created yet."
    )


# ==================================================
# INITIAL STATE
# ==================================================

if fsm.states:

    st.subheader("🎯 Initial State")

    state_names = list(fsm.states.keys())

    selected_initial = st.selectbox(
        "Select the initial state",
        state_names,
        key="initial_state_select"
    )

    col1, col2 = st.columns(2)

    with col1:

        if st.button(
            "🎯 Set Initial State",
            use_container_width=True
        ):

            fsm.set_initial_state(
                fsm.states[selected_initial]
            )

            st.success(
                f"'{selected_initial}' is now the initial state."
            )

    with col2:

        if st.button(
            "🗑️ Clear Initial State",
            use_container_width=True
        ):

            fsm.initial_state = None

            st.warning(
                "Initial state has been cleared."
            )


# ==================================================
# TRANSITION DESIGNER
# ==================================================

st.divider()

st.header("🔄 Transition Designer")

if len(fsm.states) < 2:

    st.info(
        "Add at least two states before creating a transition."
    )

else:

    state_names = list(fsm.states.keys())

    col1, col2 = st.columns(2)

    with col1:

        source_state = st.selectbox(
            "Source State",
            state_names,
            key="source_state"
        )

    with col2:

        target_state = st.selectbox(
            "Destination State",
            state_names,
            key="target_state"
        )

    event = st.text_input(
        "Event / Message",
        placeholder="Example: REQUEST",
        key="transition_event"
    )

    if st.button(
        "➕ Add Transition",
        use_container_width=True
    ):

        event = event.strip()

        if not event:

            st.error(
                "Event / message cannot be empty."
            )

        else:

            source = fsm.states[source_state]
            target = fsm.states[target_state]

            fsm.add_transition(
                source,
                target,
                event
            )

            st.success(
                f"Transition added: "
                f"{source_state} → {target_state} "
                f"({event})"
            )


# ==================================================
# CURRENT TRANSITIONS
# ==================================================

st.subheader("Current Transitions")

if fsm.transitions:

    for transition in fsm.transitions:

        source = (
            transition.source.name
            if transition.source
            else "UNKNOWN"
        )

        target = (
            transition.target.name
            if transition.target
            else "UNKNOWN"
        )

        event = (
            transition.event
            if transition.event
            else "UNKNOWN"
        )

        st.write(
            f"**{source}** ── `{event}` ──> **{target}**"
        )

else:

    st.info(
        "No transitions have been created yet."
    )

# ==================================================
# FSM VISUALIZATION
# ==================================================

st.divider()

st.header("🛰️ FSM Visualization")

if fsm.states:

    dot = graphviz.Digraph("FSM")

    dot.attr(rankdir="LR", splines="polyline")
    dot.attr(bgcolor="transparent")
    dot.attr(fontname="Helvetica")

    # Initial start node
    if fsm.initial_state:
        dot.node(
            "__start__",
            "",
            shape="point",
            width="0.15"
        )

    # States
    for state_name, state in fsm.states.items():

        if (
            fsm.initial_state
            and state == fsm.initial_state
        ):
            dot.node(
                state_name,
                state_name,
                shape="doublecircle",
                style="filled",
                fillcolor="#4CAF50",
                fontcolor="white",
                color="#2E7D32"
            )
        else:
            dot.node(
                state_name,
                state_name,
                shape="circle",
                style="filled",
                fillcolor="#1F2937",
                fontcolor="white",
                color="#64748B"
            )

    # Initial arrow
    if fsm.initial_state:
        dot.edge(
            "__start__",
            fsm.initial_state.name,
            color="#4CAF50",
            penwidth="2"
        )

    # Transitions
    for transition in fsm.transitions:

        if transition.source and transition.target:

            dot.edge(
                transition.source.name,
                transition.target.name,
                label=transition.event,
                fontsize="11",
                color="#60A5FA",
                fontcolor="#93C5FD"
            )

    st.graphviz_chart(
        dot,
        use_container_width=True
    )

else:

    st.info(
        "Create some states to visualize the protocol."
    )

# ==================================================
# FSM SUMMARY
# ==================================================

st.divider()

st.header("📊 FSM Summary")

col1, col2, col3 = st.columns(3)

with col1:

    st.metric(
        "States",
        len(fsm.states)
    )

with col2:

    st.metric(
        "Transitions",
        len(fsm.transitions)
    )

with col3:

    st.metric(
        "Initial State",
        (
            fsm.initial_state.name
            if fsm.initial_state
            else "Not Set"
        )
    )


# ==================================================
# PROTOCOL VERIFICATION
# ==================================================

st.divider()

st.header("🔍 Protocol Verification")

st.write(
    "Run the validation engine to check the protocol "
    "for structural errors, warnings, and informational findings."
)

if st.button(
    "🔍 Verify Protocol",
    use_container_width=True
):

    validator = FSMValidator()

    result = validator.validate(fsm)

    st.session_state.validation_result = result


# ==================================================
# VERIFICATION RESULTS
# ==================================================

if st.session_state.validation_result is not None:

    result = st.session_state.validation_result

    st.subheader("Verification Result")

    # ----------------------------------------------
    # Overall Status
    # ----------------------------------------------

    if result.is_valid:

        st.success(
            "✅ Protocol is structurally valid."
        )

    else:

        st.error(
            "❌ Protocol validation failed."
        )


    # ----------------------------------------------
    # Errors
    # ----------------------------------------------

    if result.errors:

        st.markdown("### ❌ Errors")

        for error in result.errors:

            st.error(error)


    # ----------------------------------------------
    # Warnings
    # ----------------------------------------------

    if result.warnings:

        st.markdown("### ⚠️ Warnings")

        for warning in result.warnings:

            st.warning(warning)


    # ----------------------------------------------
    # Information
    # ----------------------------------------------

    if result.info:

        st.markdown("### ℹ️ Information")

        for info in result.info:

            st.info(info)


    # ----------------------------------------------
    # No Issues
    # ----------------------------------------------

    if (
        not result.errors
        and not result.warnings
        and not result.info
    ):

        st.success(
            "No validation issues were detected."
        )