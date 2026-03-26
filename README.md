# Autonomous Self-Healing and Adaptive Multipath Routing System

A fault-tolerant communication network simulation built in Python that automatically detects failures, heals itself, and distributes traffic across multiple paths using adaptive routing.

> **Academic Project** — Department of Electronics and Communication, MIT Manipal  
> Authors: Navyansh Tripathi & Shrey Shukla  
> Guide: Dr. Ravilla Dilli

---

## What This Project Does

Traditional routing systems fail silently and require manual intervention. This project simulates a network that:

- **Detects** link and node failures in real time using SimPy event simulation
- **Heals itself** by automatically recalculating alternative routes
- **Splits traffic** intelligently across multiple paths based on latency, bandwidth, and packet loss
- **Logs and visualizes** performance metrics like throughput, latency, and fault recovery time

---

## Project Structure

```
cn_project/
├── config.py           ← All tunable parameters (nodes, failure rate, weights)
├── network.py          ← Builds the NetworkX graph with weighted edges
├── fault_detector.py   ← SimPy-based fault injection process
├── self_healer.py      ← Detects failed links and triggers rerouting
├── router.py           ← Dijkstra-based adaptive routing + AMTS traffic splitting
├── metrics.py          ← Logs throughput, latency, and packet loss
└── main.py             ← Runs the full simulation and generates result charts
```

---

## Core Features

### 1. Autonomous Self-Healing
The network continuously monitors all links. When a failure is detected, it automatically isolates the faulty link and reconfigures routing paths without any human intervention.

### 2. Adaptive Routing
Routes are chosen dynamically based on a composite score of:
- **Latency** (weight: 0.4)
- **Bandwidth** (weight: 0.4)
- **Packet loss** (weight: 0.2)

These weights are configurable in `config.py`.

### 3. Adaptive Multipath Traffic Splitting (AMTS)
Instead of routing all traffic over a single path, the system finds the top-k paths and distributes traffic proportionally — higher quality paths receive more traffic, congested paths receive less.

### 4. Performance Evaluation
After the simulation, three charts are generated:
- End-to-end latency over time
- Throughput over time
- Faults vs. heals histogram

---

## Requirements

- Python 3.9 or later
- macOS / Linux / Windows

### Python Libraries

```bash
pip install networkx simpy matplotlib plotly
```

---

## How to Run

**1. Clone the repository**
```bash
git clone https://github.com/your-username/cn_project.git
cd cn_project
```

**2. Create and activate a virtual environment**
```bash
python3 -m venv venv
source venv/bin/activate        # macOS/Linux
venv\Scripts\activate           # Windows
```

**3. Install dependencies**
```bash
pip install networkx simpy matplotlib plotly
```

**4. Run the simulation**
```bash
python main.py
```

**5. View results**  
Charts are displayed and also saved as `results.png` in the project folder.

---

## Configuration

Edit `config.py` to adjust simulation parameters:

```python
NUM_NODES     = 10       # Number of nodes in the network
FAILURE_PROB  = 0.2      # Probability of a link failing each tick (0.0 – 1.0)
SIM_DURATION  = 100      # Total simulation time units
SOURCE        = 0        # Source node
DEST          = 9        # Destination node
WEIGHTS       = {
    "latency":   0.4,
    "bandwidth": 0.4,
    "loss":      0.2
}
```

Increase `FAILURE_PROB` to `0.4` for more dramatic fault/heal events during demos.

---

## Sample Output

```
[t=3]  FAULT: link 3-4 failed
[t=4]  HEALED: link 1-3 restored
[t=4]  AMTS paths: [([0,1,3,8,9], 62.3%), ([0,2,3,8,9], 37.7%)]
[t=7]  FAULT: link 5-6 failed
...
Total faults: 18 | Heals: 14 | Packet drops: 3
```

---

## Tech Stack

| Tool | Purpose |
|---|---|
| Python 3.9+ | Core language |
| NetworkX | Graph creation and routing algorithms |
| SimPy | Discrete-event simulation |
| Matplotlib | Performance charts |
| Plotly | Interactive visualizations (optional) |
| VS Code | Development environment |

---

## References

1. S. Helmy and C. Kruskal, "Towards network resilience: Models and metrics," *Comput. Netw.*, vol. 52, no. 5, pp. 882–899, 2008.
2. J. F. Kurose and K. W. Ross, *Computer Networking: A Top-Down Approach*, 7th ed. Pearson, 2017.
3. S. Nelakuditi, Z. Zhang, and R. P. Tsang, "Adaptive multipath routing," in *Proc. IEEE ICC*, 2003.
4. M. Medard and R. Koetter, "Network resilience: A systematic approach," *IEEE Commun. Mag.*, vol. 42, no. 8, pp. 80–87, 2004.
5. IEEE Communications Society, "Resilient and fault-tolerant communication networks," *IEEE Network*, vol. 24, no. 5, pp. 6–13, 2010.

---

## Acknowledgements

We sincerely thank **Dr. Ravilla Dilli** and the Department of Electronics and Communication, MIT Manipal, for their guidance and support throughout this project.

---

## License

This project is for academic purposes under MIT Manipal. Not licensed for commercial use.
