import networkx as nx

def compute_edge_weight(data, weights):
    return (weights["latency"] * data["latency"] +
            weights["bandwidth"] * (1 / (data["bandwidth"] + 1)) +
            weights["loss"] * data["loss"])

def get_weighted_graph(G, weights):
    H = G.copy()
    for u, v, data in H.edges(data=True):
        H[u][v]['weight'] = compute_edge_weight(data, weights)
    return H

def adaptive_routing(G, source, dest, weights):
    """Returns best path using Dijkstra on composite weight."""
    H = get_weighted_graph(G, weights)
    try:
        path = nx.dijkstra_path(H, source, dest, weight='weight')
        return path
    except nx.NetworkXNoPath:
        return None

def amts_split(G, source, dest, weights, k=3):
    """Adaptive Multipath Traffic Splitting — finds k paths, assigns traffic weights."""
    H = get_weighted_graph(G, weights)
    try:
        paths = list(nx.shortest_simple_paths(H, source, dest, weight='weight'))[:k]
    except nx.NetworkXNoPath:
        return []
    
    # Score each path (lower cost = more traffic)
    scores = []
    for path in paths:
        cost = sum(H[path[i]][path[i+1]]['weight'] for i in range(len(path)-1))
        scores.append(1 / (cost + 1e-6))
    
    total = sum(scores)
    splits = [(path, round(score/total * 100, 1)) for path, score in zip(paths, scores)]
    return splits  # [(path_list, traffic_%), ...]