from pyvis.network import Network
import webbrowser


def interactive_visualize(
    gates,
    signal_times
):

    net = Network(
        height="850px",
        width="100%",
        bgcolor="#222222",
        font_color="white",
        directed=True
    )

    # -------------------------------------------------
    # BUILD GRAPH
    # -------------------------------------------------

    for gate in gates:

        # ---------------------------------------------
        # GATE INFORMATION
        # ---------------------------------------------

        gate_info = (
            f"Gate: {gate.name}\n"
            f"Type: {gate.gate_type}\n"
            f"Delay: {gate.delay} ns\n"
            f"Arrival: {gate.arrival_time} ns\n"
            f"Slack: {gate.slack} ns"
        )

        # ---------------------------------------------
        # GATE COLOR
        # ---------------------------------------------

        if gate.slack < 0:
            gate_color = "red"
        else:
            gate_color = "orange"

        # ---------------------------------------------
        # ADD GATE NODE
        # ---------------------------------------------

        net.add_node(
            gate.name,
            label=gate.name,
            title=gate_info,
            color=gate_color,
            shape="box",
            size=25
        )

        # ---------------------------------------------
        # INPUT SIGNALS
        # ---------------------------------------------

        for signal in gate.inputs:

            signal_info = (
                f"Signal: {signal}\n"
                f"Arrival: {signal_times[signal]} ns"
            )

            net.add_node(
                signal,
                label=signal,
                title=signal_info,
                color="lightblue",
                size=20
            )

            net.add_edge(
                signal,
                gate.name
            )

        # ---------------------------------------------
        # OUTPUT SIGNAL
        # ---------------------------------------------

        output_info = (
            f"Signal: {gate.output}\n"
            f"Arrival: {signal_times[gate.output]} ns"
        )

        net.add_node(
            gate.output,
            label=gate.output,
            title=output_info,
            color="lightgreen",
            size=20
        )

        net.add_edge(
            gate.name,
            gate.output
        )

    # -------------------------------------------------
    # PHYSICS SETTINGS
    # -------------------------------------------------

    net.barnes_hut(
        gravity=-3000,
        central_gravity=0.3,
        spring_length=150,
        spring_strength=0.05
    )

    # -------------------------------------------------
    # GENERATE HTML
    # -------------------------------------------------

    net.write_html(
        "sta_visualization.html"
    )

    # -------------------------------------------------
    # OPEN IN BROWSER
    # -------------------------------------------------

    webbrowser.open(
        "sta_visualization.html"
    )