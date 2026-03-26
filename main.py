import simpy, matplotlib.pyplot as plt
from config import *
from network import build_network
from fault_detector import fault_process
from self_healer import heal_network, get_active_subgraph
from router import adaptive_routing, amts_split
from metrics import log_metrics

metrics = {'faults': [], 'heals': [], 'latency': [], 'throughput': [], 'packet_loss': 0}
G = build_network()
env = simpy.Environment()

def simulation(env):
    env.process(fault_process(env, G, metrics))
    while True:
        yield env.timeout(1)
        heal_network(G, SOURCE, DEST, metrics, env.now)
        active = get_active_subgraph(G)
        path = adaptive_routing(active, SOURCE, DEST, WEIGHTS)
        log_metrics(metrics, env.now, path, G)
        splits = amts_split(active, SOURCE, DEST, WEIGHTS)
        if splits:
            print(f"[t={env.now}] AMTS paths: {[(p,s) for p,s in splits]}")

env.process(simulation(env))
env.run(until=SIM_DURATION)

# --- Plot results ---
fig, axes = plt.subplots(1, 3, figsize=(15, 4))
fig.suptitle("Self-Healing Adaptive Multipath Network — Results", fontsize=14)

times_l, vals_l = zip(*metrics['latency']) if metrics['latency'] else ([],[])
axes[0].plot(times_l, vals_l, color='steelblue')
axes[0].set_title("End-to-End Latency"); axes[0].set_xlabel("Time"); axes[0].set_ylabel("ms")

times_t, vals_t = zip(*metrics['throughput']) if metrics['throughput'] else ([],[])
axes[1].plot(times_t, vals_t, color='seagreen')
axes[1].set_title("Throughput"); axes[1].set_xlabel("Time"); axes[1].set_ylabel("Mbps")

fault_times = [f[0] for f in metrics['faults']]
heal_times  = [h[0] for h in metrics['heals']]
axes[2].hist([fault_times, heal_times], label=['Faults','Heals'], bins=15, color=['tomato','mediumseagreen'])
axes[2].legend(); axes[2].set_title("Faults vs Heals Over Time")

plt.tight_layout()
plt.savefig("results.png", dpi=150)
plt.show()
print(f"\nTotal faults: {len(metrics['faults'])}, Heals: {len(metrics['heals'])}, Packet drops: {metrics['packet_loss']}")