def oracle(graph):
    if (
        type(graph) is not dict
        or len(graph) != 3
        or "id" not in graph
        or "n" not in graph
        or "edges" not in graph
    ):
        raise ValueError("Invalid graph schema")

    graph_id = graph["id"]
    n = graph["n"]
    edges = graph["edges"]

    if type(graph_id) is not str or not 1 <= len(graph_id) <= 8:
        raise ValueError("Invalid graph id")

    if type(n) is not int or not 1 <= n <= 10:
        raise ValueError("Invalid vertex count")

    if type(edges) is not list:
        raise ValueError("Invalid edge collection")

    m = len(edges)

    if m > 45 or m > n * (n - 1) // 2:
        raise ValueError("Invalid edge count")

    previous_a = -1
    previous_b = -1

    for edge in edges:
        if type(edge) is not list or len(edge) != 2:
            raise ValueError("Invalid edge schema")

        a = edge[0]
        b = edge[1]

        if type(a) is not int or type(b) is not int:
            raise ValueError("Invalid vertex label")

        if not 0 <= a < b < n:
            raise ValueError("Invalid edge endpoints")

        if a < previous_a or (
            a == previous_a and b <= previous_b
        ):
            raise ValueError("Edges must be sorted and unique")

        previous_a = a
        previous_b = b

    assignment_limit = 3 ** n
    digit_limit = n * assignment_limit
    edge_limit = m * assignment_limit

    assignments = 0
    digit_visits = 0
    edge_checks = 0
    vector = [0] * n

    for index in range(assignment_limit):
        if assignments >= assignment_limit:
            raise RuntimeError("Assignment bound exceeded")
        assignments += 1

        remaining = index

        for position in range(n - 1, -1, -1):
            if digit_visits >= digit_limit:
                raise RuntimeError("Digit-visit bound exceeded")
            digit_visits += 1

            vector[position] = remaining % 3
            remaining //= 3

        valid = True

        for edge in edges:
            if edge_checks >= edge_limit:
                raise RuntimeError("Edge-check bound exceeded")
            edge_checks += 1

            if vector[edge[0]] == vector[edge[1]]:
                valid = False
                break

        if valid:
            return {
                "decision": "SAT",
                "witness": vector,
                "assignments": assignments,
                "digit_visits": digit_visits,
                "edge_checks": edge_checks,
            }

    if assignments != assignment_limit:
        raise RuntimeError("Incomplete enumeration")

    return {
        "decision": "UNSAT",
        "witness": None,
        "assignments": assignments,
        "digit_visits": digit_visits,
        "edge_checks": edge_checks,
    }
