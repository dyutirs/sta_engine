import networkx as nx
import matplotlib.pyplot as plt


def visualize_circuit(gates, critical_path):

    G = nx.DiGraph()

    # Build graph
    for gate in gates:

        gate_node = gate.name

        G.add_node(gate_node)

        # Inputs -> Gate
        for signal in gate.inputs:

            G.add_node(signal)

            G.add_edge(signal, gate_node)

        # Gate -> Output
        G.add_node(gate.output)

        G.add_edge(gate_node, gate.output)

    # -------------------------------------------------
    # CRITICAL PATH EDGE DETECTION
    # -------------------------------------------------

    critical_edges = []

    critical_gates = critical_path.split(" -> ")

    for gate in gates:

        if gate.name in critical_gates:

            # highlight inputs -> gate
            for signal in gate.inputs:

                critical_edges.append(
                    (signal, gate.name)
                )

            # highlight gate -> output
            critical_edges.append(
                (gate.name, gate.output)
            )

    # -------------------------------------------------
    # DRAW
    # -------------------------------------------------

    pos = nx.spring_layout(
        G,
        seed=42
    )

    edge_colors = []

    for edge in G.edges():

        if edge in critical_edges:
            edge_colors.append("red")
        else:
            edge_colors.append("black")

    plt.figure(figsize=(14, 8))

    nx.draw(
        G,
        pos,
        with_labels=True,
        node_size=3000,
        font_size=10,
        edge_color=edge_colors
    )

    plt.title(
        "STA Timing Graph with Critical Path"
    )

    plt.show()