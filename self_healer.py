import random
import networkx as nx

def heal_network(G, source, dest, metrics, env_now):
    # Re-enable random failed links (simulating repair)
    for u, v in G.edges():
        if not G[u][v]['active'] and random.random() < 0.3:
            G[u][v]['active'] = True
            metrics['heals'].append((env_now, u, v))

def get_active_subgraph(G):
    H = G.copy()
    dead = [(u,v) for u,v,d in G.edges(data=True) if not d['active']]
    H.remove_edges_from(dead)
    return H