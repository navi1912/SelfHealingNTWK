def log_metrics(metrics, env_now, path, G):
    if not path:
        metrics['packet_loss'] += 1
        return
    latency = sum(G[path[i]][path[i+1]]['latency'] for i in range(len(path)-1))
    bw = min(G[path[i]][path[i+1]]['bandwidth'] for i in range(len(path)-1))
    metrics['latency'].append((env_now, latency))
    metrics['throughput'].append((env_now, bw))