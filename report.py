import json
import csv


def generate_reports(
    gates,
    signal_times,
    signal_paths,
    outputs_list
):

    # -----------------------------------------
    # TEXT REPORT
    # -----------------------------------------

    with open(
        "reports/timing_report.txt",
        "w"
    ) as file:

        file.write(
            "STATIC TIMING ANALYSIS REPORT\n\n"
        )

        for gate in gates:

            file.write(
                f"{gate.name}\n"
            )

            file.write(
                f"Type: {gate.gate_type}\n"
            )

            file.write(
                f"Arrival: {gate.arrival_time} ns\n"
            )

            file.write(
                f"Slack: {gate.slack} ns\n\n"
            )

    # -----------------------------------------
    # JSON REPORT
    # -----------------------------------------

    json_data = []

    for gate in gates:

        json_data.append({

            "gate": gate.name,

            "type": gate.gate_type,

            "arrival": gate.arrival_time,

            "slack": gate.slack
        })

    with open(
        "reports/timing_report.json",
        "w"
    ) as file:

        json.dump(
            json_data,
            file,
            indent=4
        )

    # -----------------------------------------
    # CSV REPORT
    # -----------------------------------------

    with open(
        "reports/timing_report.csv",
        "w",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "Gate",
            "Type",
            "Arrival",
            "Slack"
        ])

        for gate in gates:

            writer.writerow([
                gate.name,
                gate.gate_type,
                gate.arrival_time,
                gate.slack
            ])