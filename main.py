from os import listdir
from heapq import heappop, heappush
from sys import stdin, stdout


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    pos = 1
    out = []
    append_out = out.append
    for _ in range(nums[0]):
        n = nums[pos]
        m = nums[pos + 1]
        s = nums[pos + 2]
        pos += 3
        adj = [[] for _ in range(n)]
        dist = [1 << 62] * n
        heap = []
        for _ in range(s):
            hub = nums[pos]
            pos += 1
            if dist[hub]:
                dist[hub] = 0
                heappush(heap, hub)
        # Build adjacency with edges packed as (target << 20) | weight;
        # weights are at most 10^6 < 2^20, so unpacking is two cheap ops.
        for _ in range(m):
            u = nums[pos]
            adj[u].append((nums[pos + 1] << 20) | nums[pos + 2])
            pos += 3
        # Multi-source Dijkstra. Heap entries pack (distance << 13) | node
        # because n <= 5000 < 8192, so heap comparisons are plain int compares.
        settled = bytearray(n)
        count = 0
        total = 0
        pop = heappop
        push = heappush
        while heap:
            code = pop(heap)
            u = code & 8191
            if settled[u]:
                continue
            # First pop of a node carries its shortest distance (heap order),
            # so stale larger entries only surface after it is settled.
            d = code >> 13
            settled[u] = 1
            count += 1
            total += d
            for e in adj[u]:
                v = e >> 20
                if settled[v]:
                    continue
                nd = d + (e & 1048575)
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd << 13) | v)
        append_out(f"{count} {total}")
    return "\n".join(out) + "\n"


def main():
    try:
        names = listdir("/input")
    except OSError:
        names = []
    name = None
    for cand in names:
        if cand.endswith(".in"):
            name = cand
            break
    if name is None:
        stdout.write(solve(stdin.buffer.read()))
        return
    with open("/input/" + name, "rb") as fh:
        result = solve(fh.read())
    with open("/output/" + name[:-3] + ".out", "w") as fh:
        fh.write(result)


if __name__ == "__main__":
    main()
