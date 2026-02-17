import pandas as pd
from collections import defaultdict

class Graph:

    def __init__(self):

        self.nodes = []
        self.parents = defaultdict(list)
        self.children = defaultdict(list)
        self.base_trust = {}
        self.risk = {}

def load_graph():

    g = Graph()

    nodes = pd.read_csv("data/nodes.csv")
    edges = pd.read_csv("data/edges.csv")

    for _, row in nodes.iterrows():

        nid = row["node_id"]

        g.nodes.append(nid)
        g.base_trust[nid] = row["base_trust"]
        g.risk[nid] = row["transformation_risk"]

    for _, row in edges.iterrows():

        g.parents[row["child"]].append(row["parent"])
        g.children[row["parent"]].append(row["child"])

    return g
