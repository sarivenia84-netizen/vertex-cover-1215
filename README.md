# Minimum Vertex Cover: Fast Exact Graph Kernel

Exact minimum vertex cover sizes for batches of small undirected graphs (N ≤ 40), solved as maximum independent set with a degree kernel, component decomposition and a bitmask branch-and-bound bounded by a greedy clique cover.

- Reads the batch from `/input/<id>.in`, writes one integer per line to `/output/<id>.out`.
- Python 3.13, standard library only, no network.
- Local timing: median ~0.11 s for a 64-graph random-regular batch, far under the 1.9 s cap.

![make.fun reward](https://make.fun/sarivenia84-netizen/vertex-cover-1215/reward.svg)
