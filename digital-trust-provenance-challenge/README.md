# Digital Trust Provenance Challenge

This project implements a baseline algorithm for evaluating trustworthiness
of digital content using provenance graphs.

Participants must:

1. Run the provided system.
2. Observe instability or errors during execution.
3. Identify flaws in the algorithm.
4. Fix or redesign the trust propagation model.

Key Notes:

- Graph may contain cycles.
- Trust depends on upstream AND downstream nodes.
- Current implementation may fail to converge.


--------------------------------------------------

## How to Run

1. Install dependencies:

pip install -r requirements.txt


2. Run the main program:

python src/main.py


--------------------------------------------------

## Expected Behaviour

The program will start trust propagation and print iteration steps.

Example:

Running trust propagation...
Iteration 1
Iteration 2
Iteration 3
...

After several iterations, the algorithm may fail to converge and
raise an error:

RuntimeError: Trust propagation failed to converge.

Participants must analyse and fix the algorithm.
