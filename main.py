import json
import os

from parser import parse_circuit

from timing import (
    build_timing_graph,
    run_sta_graph,
    setup_check,
    hold_check
)

from report import generate_reports

from interactive_visualize import (
    interactive_visualize
)

# =========================================================
# LOAD TIMING LIBRARY
# =========================================================

# =========================================================
# TIMING LIBRARY SELECTION
# =========================================================

print("\n===================================")
print(" TIMING LIBRARY CONFIGURATION")
print("===================================\n")

choice = input(
    "Use default timing library? (y/n): "
).lower()

# ---------------------------------------------------------
# DEFAULT LIBRARY
# ---------------------------------------------------------

if choice == "y":

    print(
        "\nUsing default timing library...\n"
    )

    with open(
        "data/default_gate_library.json",
        "r"
    ) as file:

        gate_library = json.load(file)

# ---------------------------------------------------------
# CUSTOM USER LIBRARY
# ---------------------------------------------------------

else:

    print(
        "\nEnter custom gate timing values:\n"
    )

    gate_types = [

        "AND",
        "OR",
        "XOR",
        "NAND",
        "NOR",
        "XNOR",
        "NOT",
        "BUF"
    ]

    gate_library = {}

    for gate in gate_types:

        print(f"\n--- {gate} Gate ---")

        intrinsic = float(

            input(
                "Intrinsic delay: "
            )
        )

        slew_factor = float(

            input(
                "Slew factor: "
            )
        )

        load_factor = float(

            input(
                "Load factor: "
            )
        )

        gate_library[gate] = {

            "intrinsic": intrinsic,

            "slew_factor": slew_factor,

            "load_factor": load_factor
        }

    print(
        "\nCustom timing library loaded.\n"
    )
# =========================================================
# LOAD CONSTRAINTS
# =========================================================

with open(
    "data/constraints.json",
    "r"
) as file:

    constraints = json.load(file)

clock = constraints["clock"]

input_delays = constraints["input_delays"]

required_times = constraints["output_delays"]

false_paths = constraints["false_paths"]

multicycle_paths = constraints["multicycle_paths"]

# =========================================================
# PARSE CIRCUIT
# =========================================================

(
    gates,
    ff1,
    ff2

) = parse_circuit(
    gate_library
)

# =========================================================
# BUILD TIMING GRAPH
# =========================================================

graph = build_timing_graph(
    gates
)

# =========================================================
# RUN GRAPH-BASED STA
# =========================================================

(
    signal_times,
    signal_paths

) = run_sta_graph(

    graph,

    input_delays,

    required_times,

    false_paths
)

# =========================================================
# REPORT GENERATION
# =========================================================

outputs_list = [
    "y1",
    "y2"
]

generate_reports(

    gates,

    signal_times,

    signal_paths,

    outputs_list
)

# =========================================================
# TERMINAL REPORT
# =========================================================

print("\n=================================================")

print("          STATIC TIMING ANALYSIS REPORT")

print("=================================================\n")

for gate in gates:

    print("Gate Name:", gate.name)

    print("Gate Type:", gate.gate_type)

    print("Inputs:", gate.inputs)

    print("Output:", gate.output)

    print(
        "Delay:",
        round(gate.delay, 2),
        "ns"
    )

    print(
        "Arrival Time:",
        round(gate.arrival_time, 2),
        "ns"
    )

    print(
        "Required Time:",
        round(gate.required_time, 2),
        "ns"
    )

    print(
        "Slack:",
        round(gate.slack, 2),
        "ns"
    )

    print(
        "Slew:",
        round(gate.slew, 2),
        "ns"
    )

    print(
        "Load:",
        gate.load
    )

    if gate.slack < 0:

        print(
            "Status: TIMING VIOLATION"
        )

    else:

        print(
            "Status: TIMING MET"
        )

    print()

# =========================================================
# CRITICAL PATH
# =========================================================

worst_output = max(

    outputs_list,

    key=lambda x: signal_times[x]
)

print(
    "------------- CRITICAL PATH -----------------\n"
)

print(
    "Worst Output:",
    worst_output
)

print(
    "Critical Path:",
    signal_paths[worst_output]
)

print(
    "Critical Delay:",
    round(
        signal_times[worst_output],
        2
    ),
    "ns"
)

# =========================================================
# SETUP ANALYSIS
# =========================================================

(
    setup_arrival,

    setup_required,

    setup_slack

) = setup_check(

    ff1,

    ff2,

    signal_times["y1"],

    clock["period"]
)

print("\n=================================================")

print("                SETUP ANALYSIS")

print("=================================================\n")

print(
    "Arrival Time:",
    round(setup_arrival, 2),
    "ns"
)

print(
    "Required Time:",
    round(setup_required, 2),
    "ns"
)

print(
    "Slack:",
    round(setup_slack, 2),
    "ns"
)

if setup_slack < 0:

    print(
        "SETUP VIOLATION"
    )

else:

    print(
        "SETUP MET"
    )

# =========================================================
# HOLD ANALYSIS
# =========================================================

(
    hold_arrival,

    hold_required,

    hold_slack

) = hold_check(

    ff1,

    ff2,

    signal_times["y1"]
)

print("\n=================================================")

print("                 HOLD ANALYSIS")

print("=================================================\n")

print(
    "Arrival Time:",
    round(hold_arrival, 2),
    "ns"
)

print(
    "Required Time:",
    round(hold_required, 2),
    "ns"
)

print(
    "Slack:",
    round(hold_slack, 2),
    "ns"
)

if hold_slack < 0:

    print(
        "HOLD VIOLATION"
    )

else:

    print(
        "HOLD MET"
    )

# =========================================================
# VISUALIZATION
# =========================================================

interactive_visualize(

    gates,

    signal_times
)

print(
    "\nSTA completed successfully."
)