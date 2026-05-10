import networkx as nx


# =========================================================
# FLIP FLOP CLASS
# =========================================================

class FlipFlop:

    def __init__(
        self,
        name,
        d,
        q,
        tcq,
        setup,
        hold
    ):

        self.name = name

        self.d = d

        self.q = q

        self.tcq = tcq

        self.setup = setup

        self.hold = hold


# =========================================================
# BUILD TIMING GRAPH
# =========================================================

def build_timing_graph(
    gates
):

    G = nx.DiGraph()

    for gate in gates:

        # -------------------------------------------------
        # GATE NODE
        # -------------------------------------------------

        G.add_node(
            gate.name,
            type="gate",
            obj=gate
        )

        # -------------------------------------------------
        # INPUT SIGNALS
        # -------------------------------------------------

        for signal in gate.inputs:

            G.add_node(
                signal,
                type="signal"
            )

            G.add_edge(
                signal,
                gate.name
            )

        # -------------------------------------------------
        # OUTPUT SIGNAL
        # -------------------------------------------------

        G.add_node(
            gate.output,
            type="signal"
        )

        G.add_edge(
            gate.name,
            gate.output
        )

    return G


# =========================================================
# GRAPH-BASED STA
# =========================================================

def run_sta_graph(
    graph,
    input_delays,
    required_times,
    false_paths
):

    signal_times = {}

    signal_paths = {}

    required_map = {}

    # =====================================================
    # INITIALIZE PRIMARY INPUTS
    # =====================================================

    for node in graph.nodes:

        if graph.in_degree(node) == 0:

            signal_times[node] = (
                input_delays.get(node, 0)
            )

            signal_paths[node] = node

    # =====================================================
    # TOPOLOGICAL ORDER
    # =====================================================

    topo_nodes = list(
        nx.topological_sort(graph)
    )

    # =====================================================
    # FORWARD ARRIVAL PROPAGATION
    # =====================================================

    for node in topo_nodes:

        node_data = graph.nodes[node]

        # -------------------------------------------------
        # ONLY PROCESS GATES
        # -------------------------------------------------

        if node_data["type"] != "gate":

            continue

        gate = node_data["obj"]

        max_input = -1

        critical_input = ""

        # -------------------------------------------------
        # FIND CRITICAL INPUT
        # -------------------------------------------------

        for pred in graph.predecessors(node):

            if pred not in signal_times:

                continue

            if signal_times[pred] > max_input:

                max_input = signal_times[pred]

                critical_input = pred

        # -------------------------------------------------
        # FALSE PATH CHECK
        # -------------------------------------------------

        skip_path = False

        for fp in false_paths:

            start = fp[0]

            end = fp[1]

            current_path = (
                signal_paths.get(
                    critical_input,
                    ""
                )
                + f" -> {gate.name}"
            )

            if (
                start in current_path
                and gate.output == end
            ):

                skip_path = True

                break

        # -------------------------------------------------
        # SKIP FALSE PATH
        # -------------------------------------------------

        if skip_path:

            continue

        # =================================================
        # LOAD CALCULATION
        # =================================================

        fanout = len(
            list(
                graph.successors(
                    gate.name
                )
            )
        )

        gate.load = fanout

        # =================================================
        # INPUT SLEW
        # =================================================

        input_slew = 0

        for pred in graph.predecessors(node):

            pred_node = graph.nodes[pred]

            if (
                pred_node["type"]
                == "gate"
            ):

                pred_gate = pred_node["obj"]

                input_slew = max(
                    input_slew,
                    pred_gate.slew
                )

        # =================================================
        # DELAY MODEL
        # =================================================

        intrinsic = (
            gate.delay_model["intrinsic"]
        )

        slew_factor = (
            gate.delay_model["slew_factor"]
        )

        load_factor = (
            gate.delay_model["load_factor"]
        )

        gate.delay = (

            intrinsic

            + slew_factor * input_slew

            + load_factor * fanout
        )

        # =================================================
        # OUTPUT SLEW
        # =================================================

        gate.slew = (
            input_slew
            + gate.delay * 0.2
        )

        # =================================================
        # ARRIVAL TIME
        # =================================================

        arrival = (
            max_input
            + gate.delay
        )

        gate.arrival_time = arrival

        # =================================================
        # OUTPUT SIGNAL UPDATE
        # =================================================

        for succ in graph.successors(node):

            signal_times[succ] = arrival

            signal_paths[succ] = (
                signal_paths[critical_input]
                + f" -> {gate.name}"
            )

    # =====================================================
    # ARC-BASED REQUIRED PROPAGATION
    # =====================================================

    required_arc = {}

    # -----------------------------------------------------
    # INITIALIZE OUTPUT REQUIRED TIMES
    # -----------------------------------------------------

    for signal, req in required_times.items():

        required_arc[signal] = req

    # -----------------------------------------------------
    # REVERSE TOPOLOGICAL ORDER
    # -----------------------------------------------------

    reverse_nodes = list(
        reversed(topo_nodes)
    )

    # -----------------------------------------------------
    # BACKWARD REQUIRED PROPAGATION
    # -----------------------------------------------------

    for node in reverse_nodes:

        node_data = graph.nodes[node]

        # -------------------------------------------------
        # ONLY PROCESS GATES
        # -------------------------------------------------

        if node_data["type"] != "gate":

            continue

        gate = node_data["obj"]

        # -------------------------------------------------
        # OUTPUT REQUIRED
        # -------------------------------------------------

        output_required = (
            required_arc.get(
                gate.output,
                999
            )
        )

        gate.required_time = output_required

        # -------------------------------------------------
        # INPUT REQUIRED
        # -------------------------------------------------

        input_required = (
            output_required
            - gate.delay
        )

        # -------------------------------------------------
        # ARC PROPAGATION
        # -------------------------------------------------

        for inp in gate.inputs:

            arc_key = (
                inp,
                gate.name
            )

            if (
                arc_key not in required_arc
                or input_required
                < required_arc[arc_key]
            ):

                required_arc[arc_key] = (
                    input_required
                )

        # -------------------------------------------------
        # NODE REQUIRED
        # -------------------------------------------------

        for inp in gate.inputs:

            arc_key = (
                inp,
                gate.name
            )

            if arc_key in required_arc:

                if (
                    inp not in required_map
                    or required_arc[arc_key]
                    < required_map[inp]
                ):

                    required_map[inp] = (
                        required_arc[arc_key]
                    )

        # -------------------------------------------------
        # SLACK
        # -------------------------------------------------

        gate.slack = (
            gate.required_time
            - gate.arrival_time
        )

    return (

        signal_times,

        signal_paths
    )


# =========================================================
# SETUP CHECK
# =========================================================

def setup_check(
    launch_ff,
    capture_ff,
    comb_delay,
    clock_period,
    skew=0
):

    required = (
        clock_period
        - capture_ff.setup
        - skew
    )

    arrival = (
        launch_ff.tcq
        + comb_delay
    )

    slack = required - arrival

    return (
        arrival,
        required,
        slack
    )


# =========================================================
# HOLD CHECK
# =========================================================

def hold_check(
    launch_ff,
    capture_ff,
    comb_delay,
    skew=0
):

    arrival = (
        launch_ff.tcq
        + comb_delay
    )

    required = (
        capture_ff.hold
        + skew
    )

    slack = arrival - required

    return (
        arrival,
        required,
        slack
    )