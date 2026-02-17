def explain(node, graph, trust):

    return {
        "node": node,
        "parents": graph.parents[node],
        "children": graph.children[node],
        "trust": trust[node]
    }
