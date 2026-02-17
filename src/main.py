from trust_engine.graph_loader import load_graph
from trust_engine.trust_calculator import compute_trust

def main():

    graph = load_graph()

    print("Running trust propagation...")

    trust_scores = compute_trust(graph)

    print("\nFinal Trust Scores:")
    print(trust_scores)

if __name__ == "__main__":
    main()
