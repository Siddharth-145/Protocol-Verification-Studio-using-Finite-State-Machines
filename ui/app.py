import streamlit as st
import graphviz

from model.fsm import FSM
from validation.validator import FSMValidator


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Protocol Verification Studio",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded"
)


st.markdown("""
<style>

/* =========================================================
   PROTOCOL VERIFICATION STUDIO - LIGHT UI
   ========================================================= */

/* ---------- Main application ---------- */

.stApp {
    background: #f7f9fc;
    color: #172033;
}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}


/* ---------- Global text ---------- */

p, label, span, div {
    font-family: "Segoe UI", Arial, sans-serif;
}

p {
    color: #536174;
}


/* ---------- Main title ---------- */

h1 {
    font-size: 2.6rem !important;
    font-weight: 800 !important;
    color: #18243a !important;
    letter-spacing: -0.5px;
    padding: 18px 24px !important;
    margin-bottom: 8px !important;

    background: linear-gradient(
        135deg,
        #f1edff,
        #eef6ff
    );

    border: 1px solid #dcd8f5;
    border-radius: 18px;

    box-shadow: 0 4px 14px rgba(64, 76, 110, 0.08);
}


/* ---------- Section titles ---------- */

h2 {
    font-size: 1.65rem !important;
    font-weight: 750 !important;
    color: #27345a !important;

    padding: 13px 18px !important;
    margin-top: 28px !important;
    margin-bottom: 16px !important;

    background: linear-gradient(
        90deg,
        #f1edff,
        #f8faff
    );

    border-left: 5px solid #7c5ce6;
    border-top: 1px solid #e4e0f5;
    border-right: 1px solid #e4e0f5;
    border-bottom: 1px solid #e4e0f5;

    border-radius: 12px;
}


/* ---------- Smaller section titles ---------- */

h3 {
    font-size: 1.25rem !important;
    font-weight: 700 !important;
    color: #30466d !important;

    padding: 10px 14px !important;

    background: #f2f7ff;

    border: 1px solid #dce7f7;
    border-radius: 10px;
}


/* ---------- Horizontal separators ---------- */

hr {
    border: none !important;
    border-top: 1px solid #dce2ec !important;
    margin: 28px 0 !important;
}


/* =========================================================
   CARDS / CONTAINERS
   ========================================================= */

div[data-testid="stVerticalBlockBorderWrapper"] {
    background: #ffffff;
    border: 1px solid #dfe5ef;
    border-radius: 16px;
    box-shadow: 0 4px 14px rgba(35, 50, 80, 0.06);
}


/* ---------- Metric cards ---------- */

[data-testid="metric-container"] {
    background: linear-gradient(
        135deg,
        #ffffff,
        #f5f8ff
    );

    border: 1px solid #dce4f1;
    border-radius: 15px;

    padding: 18px;

    box-shadow: 0 4px 12px rgba(40, 55, 85, 0.06);
}

[data-testid="stMetricLabel"] {
    color: #68758b !important;
    font-weight: 600 !important;
}

[data-testid="stMetricValue"] {
    color: #293b65 !important;
    font-weight: 750 !important;
}


/* =========================================================
   BUTTONS
   ========================================================= */

.stButton > button {

    width: 100%;

    min-height: 2.8rem;

    border-radius: 11px;

    border: 1px solid #cfd9ea;

    background: linear-gradient(
        135deg,
        #ffffff,
        #f2f6ff
    );

    color: #315a91;

    font-weight: 650;

    transition:
        transform 0.15s ease,
        box-shadow 0.15s ease,
        border-color 0.15s ease;
}

.stButton > button:hover {

    transform: translateY(-1px);

    border-color: #8b7be8;

    color: #684bd2;

    box-shadow:
        0 5px 14px rgba(86, 74, 170, 0.15);
}


/* ---------- Primary buttons ---------- */

.stButton > button[kind="primary"] {

    background: linear-gradient(
        135deg,
        #6f5bd3,
        #4f8fe8
    );

    color: white;

    border: none;
}

.stButton > button[kind="primary"]:hover {

    color: white;

    box-shadow:
        0 7px 18px rgba(87, 82, 190, 0.25);
}


/* =========================================================
   INPUTS
   ========================================================= */

.stTextInput input,
.stNumberInput input,
.stTextArea textarea {

    background: #ffffff !important;

    color: #24324a !important;

    border: 1px solid #d4ddea !important;

    border-radius: 10px !important;
}

.stTextInput input:focus,
.stNumberInput input:focus,
.stTextArea textarea:focus {

    border-color: #7c6ce3 !important;

    box-shadow:
        0 0 0 2px rgba(124, 108, 227, 0.12) !important;
}


/* ---------- Select boxes ---------- */

div[data-baseweb="select"] > div {

    background: #ffffff !important;

    border: 1px solid #d4ddea !important;

    border-radius: 10px !important;

    color: #26364f !important;
}


/* =========================================================
   SUCCESS / ERROR / WARNING / INFO
   ========================================================= */

.stSuccess,
.stError,
.stWarning,
.stInfo {

    border-radius: 12px !important;

    border-width: 1px !important;

    padding: 12px 16px !important;
}


/* =========================================================
   TRANSITION / STATE DISPLAY
   ========================================================= */

.state-card {

    background: #ffffff;

    border: 1px solid #dce3ef;

    border-radius: 12px;

    padding: 12px 16px;

    margin-bottom: 8px;

    box-shadow: 0 2px 7px rgba(40, 55, 80, 0.05);
}


.transition-card {

    background: #f8fbff;

    border: 1px solid #d9e5f4;

    border-radius: 12px;

    padding: 13px 18px;

    margin-bottom: 9px;
}


/* =========================================================
   TABLES
   ========================================================= */

[data-testid="stDataFrame"] {

    border: 1px solid #dce3ee;

    border-radius: 12px;

    overflow: hidden;

    box-shadow:
        0 3px 10px rgba(40, 55, 80, 0.05);
}


/* =========================================================
   EXPANDERS
   ========================================================= */

[data-testid="stExpander"] {

    background: #ffffff;

    border: 1px solid #dce3ee;

    border-radius: 12px;
}


/* =========================================================
   SIDEBAR
   ========================================================= */

section[data-testid="stSidebar"] {

    background: linear-gradient(
        180deg,
        #f4f1ff 0%,
        #f7f9ff 45%,
        #eef6ff 100%
    );

    border-right: 1px solid #dce2ef;
}


/* Sidebar headings */

section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3 {

    background: transparent;

    border: none;

    padding: 5px !important;

    color: #35456c !important;

    box-shadow: none;
}


/* =========================================================
   CHECKBOXES
   ========================================================= */

.stCheckbox label {

    color: #43536c !important;

    font-weight: 500;
}


/* =========================================================
   SLIDERS
   ========================================================= */

.stSlider {

    padding-top: 5px;
    padding-bottom: 5px;
}


/* =========================================================
   FSM VISUALIZATION AREA
   ========================================================= */

.fsm-container {

    background: #ffffff;

    border: 1px solid #d9e1ed;

    border-radius: 16px;

    padding: 18px;

    box-shadow:
        0 5px 16px rgba(35, 50, 80, 0.07);
}


/* =========================================================
   SMALL LABEL / BADGE STYLE
   ========================================================= */

.badge {

    display: inline-block;

    padding: 4px 10px;

    border-radius: 20px;

    background: #eeeaff;

    color: #654fd0;

    font-size: 0.82rem;

    font-weight: 650;
}


/* =========================================================
   FOOTER
   ========================================================= */

.footer {

    margin-top: 40px;

    padding-top: 18px;

    border-top: 1px solid #dce2ec;

    text-align: center;

    color: #8a96a8;

    font-size: 0.85rem;
}

</style>
""", unsafe_allow_html=True)


# ============================================================
# SESSION STATE
# ============================================================

if "fsm" not in st.session_state:
    st.session_state.fsm = FSM("Untitled Protocol")

if "validation_result" not in st.session_state:
    st.session_state.validation_result = None

fsm = st.session_state.fsm


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.markdown("## 🔍 Protocol Studio")

    st.caption("Finite State Machine Designer")

    st.divider()

    st.markdown("### Project")

    st.write(f"**Protocol:** {fsm.name}")

    st.write(f"**States:** {len(fsm.states)}")

    st.write(f"**Transitions:** {len(fsm.transitions)}")

    st.divider()

    if st.button(
        "🔄 Reset Protocol",
        use_container_width=True
    ):

        st.session_state.fsm = FSM("Untitled Protocol")
        st.session_state.validation_result = None

        st.rerun()

    st.divider()

    st.caption("Protocol Verification Studio")
    st.caption("FSM-based protocol modeling and validation")


# ============================================================
# HEADER
# ============================================================

st.markdown(
    "# 🔍 Protocol Verification Studio"
)

st.markdown(
    '<div class="subtitle">'
    "Design, visualize, and verify communication protocols "
    "using Finite State Machines."
    "</div>",
    unsafe_allow_html=True
)

st.divider()


# ============================================================
# PROTOCOL CONFIGURATION
# ============================================================

st.header("📋 Protocol Configuration")

protocol_name = st.text_input(
    "Protocol / FSM Name",
    value=fsm.name,
    key="protocol_name"
)

if protocol_name.strip():
    fsm.name = protocol_name.strip()


# ============================================================
# DESIGN SECTION
# ============================================================

st.divider()

st.header("⚙️ FSM Designer")

designer_col1, designer_col2 = st.columns(2)


# ============================================================
# STATE DESIGNER
# ============================================================

with designer_col1:

    st.markdown("### States")

    state_name = st.text_input(
        "State Name",
        placeholder="Example: IDLE",
        key="state_name"
    )

    if st.button(
        "➕ Add State",
        use_container_width=True
    ):

        state_name = state_name.strip()

        if not state_name:

            st.error(
                "State name cannot be empty."
            )

        elif state_name in fsm.states:

            st.warning(
                f"State '{state_name}' already exists."
            )

        else:

            fsm.add_state(state_name)

            st.success(
                f"State '{state_name}' added."
            )


# ============================================================
# INITIAL STATE
# ============================================================

    if fsm.states:

        st.markdown("### Initial State")

        state_names = list(fsm.states.keys())

        selected_initial = st.selectbox(
            "Select initial state",
            state_names,
            key="initial_state_select"
        )

        col_a, col_b = st.columns(2)

        with col_a:

            if st.button(
                "🎯 Set Initial",
                use_container_width=True
            ):

                fsm.set_initial_state(
                    fsm.states[selected_initial]
                )

                st.success(
                    f"'{selected_initial}' set as initial state."
                )

        with col_b:

            if st.button(
                "Clear",
                use_container_width=True
            ):

                fsm.initial_state = None
                st.warning(
                    "Initial state cleared."
                )


# ============================================================
# TRANSITION DESIGNER
# ============================================================

with designer_col2:

    st.markdown("### Transitions")

    if len(fsm.states) < 2:

        st.info(
            "Add at least two states to create transitions."
        )

    else:

        state_names = list(fsm.states.keys())

        source_state = st.selectbox(
            "Source State",
            state_names,
            key="source_state"
        )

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

                fsm.add_transition(
                    fsm.states[source_state],
                    fsm.states[target_state],
                    event
                )

                st.success(
                    f"{source_state} → {target_state} "
                    f"via '{event}'"
                )


# ============================================================
# CURRENT MODEL
# ============================================================

st.divider()

st.header("📐 Current Protocol Model")

model_col1, model_col2 = st.columns([1, 2])


# ============================================================
# STATE LIST
# ============================================================

with model_col1:

    st.markdown("### States")

    if fsm.states:

        for state in fsm.states.values():

            if (
                fsm.initial_state
                and state == fsm.initial_state
            ):

                st.markdown(
                    f"🟢 **{state.name}**  \n"
                    "`INITIAL`"
                )

            else:

                st.markdown(
                    f"⚪ **{state.name}**"
                )

    else:

        st.info("No states created.")


    st.markdown("### Transitions")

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

            st.markdown(
                f"`{event}`  \n"
                f"**{source}** → **{target}**"
            )

    else:

        st.info("No transitions created.")


# ============================================================
# FSM VISUALIZATION
# ============================================================

with model_col2:

    st.markdown("### FSM Visualization")

    if fsm.states:

        dot = graphviz.Digraph("FSM")

        dot.attr(
            rankdir="LR",
            bgcolor="transparent",
            splines="polyline",
            nodesep="0.7",
            ranksep="1"
        )

        dot.attr(
            "node",
            fontname="Helvetica",
            fontsize="12"
        )

        dot.attr(
            "edge",
            fontname="Helvetica",
            fontsize="10"
        )

        # Initial arrow
        if fsm.initial_state:

            dot.node(
                "__start__",
                "",
                shape="point",
                width="0.12"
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
                    fillcolor="#16a34a",
                    color="#15803d",
                    fontcolor="white"
                )

            else:

                dot.node(
                    state_name,
                    state_name,
                    shape="circle",
                    style="filled",
                    fillcolor="#334155",
                    color="#64748b",
                    fontcolor="white"
                )

        # Initial state arrow
        if fsm.initial_state:

            dot.edge(
                "__start__",
                fsm.initial_state.name,
                color="#22c55e",
                penwidth="2"
            )

        # Transitions
        for transition in fsm.transitions:

            if (
                transition.source
                and transition.target
            ):

                dot.edge(
                    transition.source.name,
                    transition.target.name,
                    label=transition.event,
                    color="#60a5fa",
                    fontcolor="#93c5fd",
                    penwidth="1.5"
                )

        st.graphviz_chart(
            dot,
            use_container_width=True
        )

    else:

        st.info(
            "Create states to generate the FSM visualization."
        )


# ============================================================
# SUMMARY
# ============================================================

st.divider()

st.header("📊 Protocol Summary")

summary_col1, summary_col2, summary_col3, summary_col4 = st.columns(4)

with summary_col1:

    st.metric(
        "States",
        len(fsm.states)
    )

with summary_col2:

    st.metric(
        "Transitions",
        len(fsm.transitions)
    )

with summary_col3:

    st.metric(
        "Initial State",
        (
            fsm.initial_state.name
            if fsm.initial_state
            else "Not Set"
        )
    )

with summary_col4:

    if st.session_state.validation_result is None:

        st.metric(
            "Status",
            "Not Verified"
        )

    elif st.session_state.validation_result.is_valid:

        st.metric(
            "Status",
            "VALID"
        )

    else:

        st.metric(
            "Status",
            "INVALID"
        )


# ============================================================
# VERIFICATION
# ============================================================

st.divider()

st.header("🔍 Protocol Verification")

st.caption(
    "Run the validation engine to analyze the current protocol."
)

if st.button(
    "🔍 Verify Protocol",
    use_container_width=True
):

    validator = FSMValidator()

    result = validator.validate(fsm)

    st.session_state.validation_result = result


# ============================================================
# VERIFICATION RESULTS
# ============================================================

if st.session_state.validation_result is not None:

    result = st.session_state.validation_result

    st.markdown("### Verification Result")

    if result.is_valid:

        st.markdown(
            '<div class="status-valid">'
            "✓ PROTOCOL VALID"
            "</div>",
            unsafe_allow_html=True
        )

    else:

        st.markdown(
            '<div class="status-invalid">'
            "✕ PROTOCOL INVALID"
            "</div>",
            unsafe_allow_html=True
        )


    st.write("")


    # --------------------------------------------------------
    # Result Counters
    # --------------------------------------------------------

    result_col1, result_col2, result_col3 = st.columns(3)

    with result_col1:

        st.metric(
            "Errors",
            len(result.errors)
        )

    with result_col2:

        st.metric(
            "Warnings",
            len(result.warnings)
        )

    with result_col3:

        st.metric(
            "Information",
            len(result.info)
        )


    # --------------------------------------------------------
    # Errors
    # --------------------------------------------------------

    if result.errors:

        st.markdown("### ❌ Errors")

        for error in result.errors:

            st.error(error)


    # --------------------------------------------------------
    # Warnings
    # --------------------------------------------------------

    if result.warnings:

        st.markdown("### ⚠️ Warnings")

        for warning in result.warnings:

            st.warning(warning)


    # --------------------------------------------------------
    # Information
    # --------------------------------------------------------

    if result.info:

        st.markdown("### ℹ️ Information")

        for info in result.info:

            st.info(info)


    # --------------------------------------------------------
    # No Findings
    # --------------------------------------------------------

    if (
        not result.errors
        and not result.warnings
        and not result.info
    ):

        st.success(
            "No validation issues were detected."
        )