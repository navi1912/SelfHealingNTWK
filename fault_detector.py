import simpy, random

def fault_process(env, G, metrics, failure_prob=0.2):
    while True:
        yield env.timeout(1)
        for u, v in list(G.edges()):
            if G[u][v]['active'] and random.random() < failure_prob:
                G[u][v]['active'] = False
                metrics['faults'].append((env.now, u, v))
                print(f"[t={env.now}] FAULT: link {u}-{v} failed")