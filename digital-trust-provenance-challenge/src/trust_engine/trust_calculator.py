def average(values):

    if len(values) == 0:
        return 0

    return sum(values) / len(values)

def compute_trust(graph):

    trust = {n: graph.base_trust[n] for n in graph.nodes}

    changed = True
    iteration = 0

    while changed:

        iteration += 1
        print(f"Iteration {iteration}")

        changed = False

        for node in graph.nodes:

            parent_score = average([trust[p] for p in graph.parents[node]])
            child_penalty = average([100 - trust[c] for c in graph.children[node]])

            new_score = (
                0.6 * graph.base_trust[node]
                + 0.3 * parent_score
                - 0.1 * graph.risk[node]
                + 0.2 * child_penalty
            )

            # BUGS:
            # - cyclic dependency
            # - no damping
            # - no clamping
            # - downstream feedback loop

            if abs(new_score - trust[node]) > 0.0001:
                trust[node] = new_score
                changed = True

        if iteration > 60:
            raise RuntimeError(
                "Trust propagation failed to converge."
            )

    return trust
