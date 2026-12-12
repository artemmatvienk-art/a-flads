from collections import deque

graph = {
    0: [6, 2],
    1: [0, 9],
    2: [6],
    3: [],
    4: [3],
    5: [],
    6: [],
    9: []
}

start = 0

print("BFS:")
queue = deque([start])
visited = []

while queue:
    node = queue.popleft()

    if node not in visited:
        visited.append(node)
        print("BFS відвідано:", node)

        for x in graph[node]:
            queue.append(x)


print("\nDFS:")
visited = []

def dfs(node):
    if node not in visited:
        visited.append(node)
        print("DFS відвідано:", node)

        for x in graph[node]:
            dfs(x)

dfs(start)


print("\nДейкстра:")

weighted_graph = {
    0: {6: 1, 2: 1},
    1: {0: 1, 9: 1},
    2: {6: 1},
    3: {},
    4: {3: 1},
    5: {},
    6: {},
    9: {}
}

start = 0
end = 6

dist = {x: float('inf') for x in weighted_graph}
dist[start] = 0
visited = []
path = {}

while len(visited) < len(weighted_graph):
    current = None

    for x in weighted_graph:
        if x not in visited:
            if current is None or dist[x] < dist[current]:
                current = x

    if current is None or dist[current] == float('inf'):
        break

    visited.append(current)

    for x in weighted_graph[current]:
        new_dist = dist[current] + weighted_graph[current][x]

        if new_dist < dist[x]:
            dist[x] = new_dist
            path[x] = current

print("Відстань:", dist[end])
print("Маршрут:", [start, end])
