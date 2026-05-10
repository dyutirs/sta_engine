# Static Timing Analysis (STA) Engine

A Python-based educational Static Timing Analysis (STA) engine for synthesized Verilog netlists.

This project demonstrates core Electronic Design Automation (EDA) concepts including:

- Gate-level timing propagation
- Critical path analysis
- Setup and hold checks
- Slack computation
- Timing violations
- False path constraints
- Slew-aware delay modeling
- Load-aware delay modeling
- Interactive timing graph visualization

The engine supports synthesized Verilog netlists generated using Yosys and performs graph-based timing analysis similar to industrial STA flows.

---

# Features

## Timing Analysis
- Forward timing propagation
- Arrival time computation
- Required time computation
- Slack analysis
- Critical path extraction
- Setup timing checks
- Hold timing checks

## Advanced Timing Support
- False path constraints
- Multi-output timing analysis
- Slew-aware delay modeling
- Load-aware delay modeling
- Custom timing library support

## Visualization
- Interactive timing graph visualization
- Critical path highlighting
- Timing violation highlighting

## Synthesis Flow
- RTL Verilog support
- Gate-level netlist generation using Yosys
- Timing graph construction from synthesized netlists

---


# Project Architecture

```text
RTL Verilog
     ↓
Yosys Synthesis
     ↓
Gate-Level Netlist
     ↓
Parser
     ↓
Timing Graph Construction
     ↓
Forward STA Propagation
     ↓
Slack / Critical Path Analysis
     ↓
Visualization + Reports
```

# Project Structure

```text
sta_engine/

├── circuits/
├── data/
├── outputs/
├── reports/
│
├── main.py
├── parser.py
├── timing.py
├── report.py
├── interactive_visualize.py
│
├── synthesized_netlist.v
├── run_yosys.ys
├── simple_cells.v
│
├── requirements.txt
├── README.md
```
