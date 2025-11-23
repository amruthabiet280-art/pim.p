import random
import math
import csv
import matplotlib.pyplot as plt
from collections import defaultdict, deque


# ============================================================
#               NETWORK GENERATION (RANDOM GRAPH)
# ============================================================

def generate_random_graph(n, link_prob=0.25):
    graph = defaultdict(list)
    for i in range(n):
        for j in range(i + 1, n):
            if random.random() < link_prob:
                graph[i].append(j)
                graph[j].append(i)
    return graph


# ============================================================
#                       PIM-DM MODEL
# ============================================================

def pim_dm(graph, source, receivers):
    visited = set()
    q = deque([source])

    initial_flood_bytes = 0
    prune_msgs = 0

    while q:
        node = q.popleft()
        if node in visited:
            continue
        visited.add(node)

        initial_flood_bytes += 1000  # 1 KB assumed

        for neigh in graph[node]:
            if neigh not in visited:
                q.append(neigh)
            if neigh not in receivers:
                prune_msgs += 1

    steady_bytes = len(receivers) * 1000
    return initial_flood_bytes, steady_bytes, prune_msgs


# ============================================================
#                       PIM-SM MODEL
# ============================================================

def shortest_path(graph, src, dst):
    q = deque([(src, 0)])
    visited = set()

    while q:
        node, dist = q.popleft()
        if node == dst:
            return dist
        visited.add(node)
        for neigh in graph[node]:
            if neigh not in visited:
                q.append((neigh, dist + 1))
    return None


def pim_sm(graph, source, rp, receivers):
    join_msgs = 0
    data_bytes = 0

    for r in receivers:
        d = shortest_path(graph, r, rp)
        if d is not None:
            join_msgs += 1

    for r in receivers:
        d1 = shortest_path(graph, source, rp)
        d2 = shortest_path(graph, rp, r)
        if d1 is not None and d2 is not None:
            hops = d1 + d2
            data_bytes += hops * 1000

    return data_bytes, join_msgs


# ============================================================
#                  EXPERIMENT (DENSITY SWEEP)
# ============================================================

def run_experiment():
    n = 15
    graph = generate_random_graph(n, link_prob=0.30)
    s
 