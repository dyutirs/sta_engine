from timing import FlipFlop


# =========================================================
# GATE CLASS
# =========================================================

class Gate:

    def __init__(
        self,
        name,
        gate_type,
        inputs,
        output,
        delay
    ):

        self.name = name

        self.gate_type = gate_type

        self.inputs = inputs

        self.output = output

        self.delay_model = delay

        self.delay = 0

        self.slew = 0

        self.load = 0

        self.arrival_time = 0

        self.required_time = 999

        self.slack = 0


# =========================================================
# DETECT GATE TYPE
# =========================================================

def detect_gate_type(
    expression
):

    if "&" in expression and "~" in expression:

        return "NAND"

    elif "|" in expression and "~" in expression:

        return "NOR"

    elif "^" in expression and "~" in expression:

        return "XNOR"

    elif "&" in expression:

        return "AND"

    elif "|" in expression:

        return "OR"

    elif "^" in expression:

        return "XOR"

    elif "~" in expression:

        return "NOT"

    else:

        return "BUF"


# =========================================================
# EXTRACT INPUTS
# =========================================================

def extract_inputs(
    expression
):

    expression = (
        expression
        .replace("~", "")
        .replace("(", "")
        .replace(")", "")
        .replace("&", " ")
        .replace("|", " ")
        .replace("^", " ")
    )

    signals = expression.split()

    return signals


# =========================================================
# PARSE SYNTHESIZED NETLIST
# =========================================================

def parse_circuit(
    gate_library
):

    gates = []

    gate_count = 1

    # -------------------------------------------------
    # OPEN NETLIST
    # -------------------------------------------------

    with open(
        "synthesized_netlist.v",
        "r"
    ) as file:

        lines = file.readlines()

    # -------------------------------------------------
    # PARSE ASSIGNS
    # -------------------------------------------------

    for line in lines:

        line = line.strip()

        # ONLY PARSE ASSIGN LINES
        if not line.startswith("assign"):

            continue

        # REMOVE KEYWORDS
        line = (
            line
            .replace("assign", "")
            .replace(";", "")
            .strip()
        )

        # SPLIT OUTPUT / EXPRESSION
        output, expression = (
            line.split("=")
        )

        output = output.strip()

        expression = expression.strip()

        # ---------------------------------------------
        # GATE TYPE
        # ---------------------------------------------

        gate_type = detect_gate_type(
            expression
        )

        # ---------------------------------------------
        # INPUTS
        # ---------------------------------------------

        inputs = extract_inputs(
            expression
        )

        # ---------------------------------------------
        # DELAY
        # ---------------------------------------------

        delay = gate_library.get(
    gate_type,
    {
        "intrinsic": 1,
        "slew_factor": 0,
        "load_factor": 0
    }
)

        # ---------------------------------------------
        # CREATE GATE
        # ---------------------------------------------

        gate = Gate(

            f"G{gate_count}",

            gate_type,

            inputs,

            output,

            delay
        )

        gates.append(gate)

        gate_count += 1

    # -------------------------------------------------
    # FLIP FLOPS
    # -------------------------------------------------

    ff1 = FlipFlop(
        "FF1",
        "din",
        "launch_q",
        1,
        1,
        0.5
    )

    ff2 = FlipFlop(
        "FF2",
        "y1",
        "capture_q",
        1,
        1,
        0.5
    )

    return (
        gates,
        ff1,
        ff2
    )