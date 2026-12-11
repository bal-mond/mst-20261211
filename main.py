import os

# Minimum Spanning Tree Blitz — fast exact Kruskal solver.
# Reads /input/<id>.in, writes the MST total (or -1) to /output/<id>.out.
# Exact Python ints only: weights reach 2**62 - 1 and totals pass 2**63.

def main():
    in_dir = "/input"
    out_dir = "/output"
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()

    nums = map(int, data.split())
    it = iter(nums)
    n = next(it)
    m = next(it)

    if n == 1:
        ans = 0
    elif m < n - 1:
        ans = -1
    else:
        # Pack each edge into one int: w << 32 | u << 16 | v
        # (n <= 50000 < 2**16, so u and v fit in 16 bits each).
        # Sorting plain ints is faster than sorting tuples, and loops
        # (u == v) are dropped here since they can never join the tree.
        # The zip(it, it, it) triple iterator is the fastest pure-Python
        # way to consume the flat int stream in groups of three.
        # When the weight range is small (e.g. the many-repeated-weights
        # test with weights 1..3), counting sort beats comparison sort.
        edges = []
        append = edges.append
        maxw = 0
        for u, v, w in zip(it, it, it):
            if u != v:
                append((w << 32) | (u << 16) | v)
                if w > maxw:
                    maxw = w
        if maxw <= 65535 and len(edges) > 4096:
            cnt = [0] * (maxw + 1)
            for p in edges:
                cnt[p >> 32] += 1
            nxt = [0] * (maxw + 1)
            s = 0
            for i in range(maxw + 1):
                nxt[i] = s
                s += cnt[i]
            out = [0] * len(edges)
            for p in edges:
                w = p >> 32
                out[nxt[w]] = p
                nxt[w] += 1
            edges = out
        else:
            edges.sort()

        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1
        for p in edges:
            w = p >> 32
            u = (p >> 16) & 0xFFFF
            v = p & 0xFFFF
            # find(u) with path halving, inlined
            while parent[u] != u:
                parent[u] = parent[parent[u]]
                u = parent[u]
            ru = u
            while parent[v] != v:
                parent[v] = parent[parent[v]]
                v = parent[v]
            rv = v
            if ru != rv:
                if size[ru] < size[rv]:
                    ru, rv = rv, ru
                parent[rv] = ru
                size[ru] += size[rv]
                total += w
                taken += 1
                if taken == need:
                    break
        ans = total if taken == need else -1

    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "wb") as f:
        f.write(str(ans).encode() + b"\n")


main()
