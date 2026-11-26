# -*- coding: utf-8 -*-
import heapq

def dijkstra(graph, start):
    dist = {v: float('inf') for v in graph}
    pred = {v: -1 for v in graph}
    dist[start] = 0
    pq = [(0, start)]

    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue
        for v, weight in graph[u]:
            if dist[u] + weight < dist[v]:
                dist[v] = dist[u] + weight
                pred[v] = u
                heapq.heappush(pq, (dist[v], v))
    return pred, dist

def get_path(pred, target):
    path = []
    curr = target
    while curr != -1:
        path.append(str(curr))
        curr = pred[curr]
    return " -> ".join(reversed(path))

if __name__ == "__main__":
    G = {
        1: [(3, 6), (4, 7), (6, 8)],
        2: [(4, 3), (5, 4), (6, 2)],
        3: [(1, 6), (6, 3), (8, 7)],
        4: [(1, 7), (2, 3), (5, 9)],
        5: [(2, 4), (4, 9), (7, 5)],
        6: [(1, 8), (2, 2), (3, 3), (7, 9), (8, 3)],
        7: [(5, 5), (6, 9)],
        8: [(3, 7), (6, 3)]
    }

    start_node = 1
    pred, dist = dijkstra(G, start_node)
    print("=== РЕЗУЛЬТАТ РОБОТИ АЛГОРИТМУ ДЕЙКСТРИ (s = 1) ===")
    for v in sorted(G.keys()):
        if v != start_node:
            print(f"1 -> {v}: шлях = {get_path(pred, v):<18} | вага = {dist[v]}")
