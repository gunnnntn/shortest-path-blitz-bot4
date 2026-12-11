import os
from heapq import heappop, heappush

INF = 10 ** 30


def solve():
    if os.path.isdir("/input"):
        in_dir = "/input"
        out_dir = "/output"
    else:
        in_dir = "input"
        out_dir = "output"

    name = None
    for entry in os.listdir(in_dir):
        if entry.endswith(".in"):
            name = entry
            break
    if name is None:
        return

    with open(os.path.join(in_dir, name), "rb") as fh:
        nums = list(map(int, fh.read().split()))

    if not nums:
        answers = []
    else:
        n, m, q = nums[0], nums[1], nums[2]
        # Size n+1 so both 0-based and 1-based node ids work unchanged.
        adj = [[] for _ in range(n + 1)]
        pos = 3
        end = pos + 3 * m
        while pos < end:
            u = nums[pos]
            v = nums[pos + 1]
            if u != v:
                adj[u].append((v, nums[pos + 2]))
            pos += 3

        answers = [-1] * q
        by_source = {}
        for i in range(q):
            s = nums[pos]
            t = nums[pos + 1]
            pos += 2
            if s == t:
                answers[i] = 0
            else:
                group = by_source.get(s)
                if group is None:
                    by_source[s] = [(t, i)]
                else:
                    group.append((t, i))

        run_queries(adj, by_source, answers, n)

    if not os.path.isdir(out_dir):
        os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out"
    with open(os.path.join(out_dir, out_name), "w") as fh:
        if answers:
            fh.write("\n".join(map(str, answers)))
            fh.write("\n")


def run_queries(adj, by_source, answers, n):
    dist = [INF] * (n + 1)
    push = heappush
    pop = heappop
    inf = INF

    for source, group in by_source.items():
        targets = {t for t, _ in group}
        touched = [source]
        dist[source] = 0
        heap = [(0, source)]

        while heap:
            d, u = pop(heap)
            if d != dist[u]:
                continue
            if u in targets:
                targets.discard(u)
                if not targets:
                    break
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    if dist[v] == inf:
                        touched.append(v)
                    dist[v] = nd
                    push(heap, (nd, v))

        for t, i in group:
            dt = dist[t]
            if dt != inf:
                answers[i] = dt
        for node in touched:
            dist[node] = inf


if __name__ == "__main__":
    solve()
