def solve(graph, method):
    if type(method) is not str or method not in ("A", "B", "C"):
        raise ValueError("Invalid method")

    if type(graph) is not dict or len(graph) != 3:
        raise ValueError("Invalid graph schema")

    if "id" not in graph or "n" not in graph or "edges" not in graph:
        raise ValueError("Invalid graph keys")

    graph_id = graph["id"]
    n = graph["n"]
    edges = graph["edges"]

    if type(graph_id) is not str or not 1 <= len(graph_id) <= 8:
        raise ValueError("Invalid graph id")

    if type(n) is not int or not 1 <= n <= 10:
        raise ValueError("Invalid vertex count")

    if type(edges) is not list:
        raise ValueError("Invalid edge container")

    if len(edges) > 45 or len(edges) > n * (n - 1) // 2:
        raise ValueError("Too many edges")

    previous_i = -1
    previous_j = -1

    for edge in edges:
        if type(edge) is not list or len(edge) != 2:
            raise ValueError("Invalid edge")

        i = edge[0]
        j = edge[1]

        if type(i) is not int or type(j) is not int:
            raise ValueError("Invalid vertex label")

        if not 0 <= i < j < n:
            raise ValueError("Noncanonical edge")

        if i < previous_i or (i == previous_i and j <= previous_j):
            raise ValueError("Unsorted or duplicate edge")

        previous_i = i
        previous_j = j

    T = (3 ** (n + 1) - 1) // 2
    I = (3 ** n - 1) // 2
    S = (3 ** (n + 1) - 2 * n - 3) // 4
    pair_bound = n * (n - 1) // 2

    limits = {
        "nodes": T,
        "internal_states": I,
        "trials": 3 * I,
        "assignments": T - 1,
        "backtracks": T - 1,
        "selector_inspections": n * I,
        "branch_neighbor_inspections": (n - 1) * 3 * I,
        "branch_color_comparisons": (n - 1) * 3 * I,
        "mrv_scores": S,
        "mrv_probes": 3 * S,
        "heuristic_neighbor_inspections": 3 * S * (n - 1),
        "heuristic_color_comparisons": 3 * S * (n - 1),
        "mrv_key_comparisons": S - I,
        "degree_entries": 2 * pair_bound,
        "sort_comparisons": pair_bound,
        "sort_shifts": pair_bound,
    }

    counters = {key: 0 for key in limits}

    def bump(key):
        if counters[key] >= limits[key]:
            raise RuntimeError("Counter bound exceeded: " + key)
        counters[key] += 1

    adjacency = [[] for _ in range(n)]

    for edge in edges:
        i = edge[0]
        j = edge[1]
        adjacency[i].append(j)
        adjacency[j].append(i)

    # Canonical lexicographic edges produce ascending neighbor lists.
    colors = [-1] * n
    order = list(range(n))

    if method == "B":
        degrees = [0] * n

        for v in range(n):
            for neighbor in adjacency[v]:
                bump("degree_entries")
                degrees[v] += 1

        # Insertion sort: descending original degree, ascending label.
        for i in range(1, n):
            candidate = order[i]
            j = i - 1

            while j >= 0:
                current = order[j]
                bump("sort_comparisons")

                precedes = (
                    degrees[candidate] > degrees[current]
                    or (
                        degrees[candidate] == degrees[current]
                        and candidate < current
                    )
                )

                if not precedes:
                    break

                bump("sort_shifts")
                order[j + 1] = current
                j -= 1

            order[j + 1] = candidate

    def feasible(vertex, color, heuristic):
        if heuristic:
            inspection_key = "heuristic_neighbor_inspections"
            comparison_key = "heuristic_color_comparisons"
        else:
            inspection_key = "branch_neighbor_inspections"
            comparison_key = "branch_color_comparisons"

        for neighbor in adjacency[vertex]:
            bump(inspection_key)
            assigned_color = colors[neighbor]

            if assigned_color != -1:
                bump(comparison_key)
                if assigned_color == color:
                    return False

        return True

    def select_vertex():
        if method == "A" or method == "B":
            for vertex in order:
                bump("selector_inspections")
                if colors[vertex] == -1:
                    return vertex

            raise RuntimeError("No unassigned vertex")

        best_vertex = -1
        best_score = 4

        for vertex in range(n):
            bump("selector_inspections")

            if colors[vertex] != -1:
                continue

            bump("mrv_scores")
            score = 0

            for color in range(3):
                bump("mrv_probes")
                if feasible(vertex, color, True):
                    score += 1

            if best_vertex == -1:
                best_vertex = vertex
                best_score = score
            else:
                bump("mrv_key_comparisons")

                # Ascending iteration already resolves equal scores by label.
                if score < best_score:
                    best_vertex = vertex
                    best_score = score

        if best_vertex == -1:
            raise RuntimeError("No unassigned vertex")

        return best_vertex

    def dfs(depth):
        if depth < 0 or depth > n:
            raise RuntimeError("DFS depth bound exceeded")

        bump("nodes")

        if depth == n:
            return True

        bump("internal_states")
        vertex = select_vertex()

        for color in range(3):
            bump("trials")

            if feasible(vertex, color, False):
                bump("assignments")
                colors[vertex] = color

                if dfs(depth + 1):
                    return True

                bump("backtracks")
                colors[vertex] = -1

        return False

    sat = dfs(0)

    return {
        "decision": "SAT" if sat else "UNSAT",
        "witness": colors[:] if sat else None,
        "counters": counters,
    }
