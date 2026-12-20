# 32 Road Networks: Fastest Python Shortest Paths

[![make.fun](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/kongkong070/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/kongkong070/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

`main.py` reads the single `/input/<id>.in` file (falling back to stdin for
the public sample) and writes `/output/<id>.out`, one line per map:
reachable-node count and sum of shortest distances from the nearest hub.

Approach: parse all integers in one C-speed `map(int, data.split())` pass,
build adjacency with edges packed as `(target << 20) | weight`, then run a
single multi-source Dijkstra per map with heap entries packed as
`(distance << 13) | node` so heap comparisons are plain integer compares.
A settled bytearray skips stale heap entries and settled targets.
