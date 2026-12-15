import sys, glob, os
sys.setrecursionlimit(10000)

def solve_one(n, edges):
    adj = [0] * n
    for u, v in edges:
        if u != v:
            adj[u] |= 1 << v
            adj[v] |= 1 << u
    memo = {}

    def bits(m):
        while m:
            b = m & -m
            yield b.bit_length() - 1, b
            m ^= b

    def greedy(mask):
        # Several deterministic greedy covers; keep the smallest.
        best = mask.bit_count()
        for mode in range(2):
            m, cnt = mask, 0
            while True:
                # strip isolated vertices
                iso = 0
                for v, b in bits(m):
                    if not (adj[v] & m):
                        iso |= b
                m &= ~iso
                if not m:
                    break
                if mode == 0:
                    v = max((v for v, _ in bits(m)), key=lambda x: (adj[x] & m).bit_count())
                else:
                    v = min((v for v, _ in bits(m) if adj[v] & m),
                            key=lambda x: (adj[x] & m).bit_count())
                    v = max((y for y, _ in bits(adj[v] & m)),
                            key=lambda x: (adj[x] & m).bit_count())
                m &= ~(1 << v)
                cnt += 1
            best = min(best, cnt)
        return best

    def matching_lb(mask):
        # Greedy maximal matching (lowest-degree edge first) = edge packing bound.
        m, cnt = mask, 0
        while True:
            pick, pick_deg = None, 10 ** 9
            for v, _ in bits(m):
                nb = adj[v] & m
                if nb:
                    d = nb.bit_count()
                    if d < pick_deg:
                        pick_deg, pick = d, (v, (nb & -nb).bit_length() - 1)
                        if d == 1:
                            break
            if pick is None:
                return cnt
            u, v = pick
            m &= ~((1 << u) | (1 << v))
            cnt += 1

    def components(mask):
        comps = []
        m = mask
        while m:
            seed = m & -m
            comp, frontier = seed, seed
            while frontier:
                nxt = 0
                for v, _ in bits(frontier):
                    nxt |= adj[v]
                frontier = nxt & m & ~comp
                comp |= frontier
            comps.append(comp)
            m &= ~comp
        return comps

    def mvc(mask):
        got = memo.get(mask)
        if got is not None:
            return got
        # Remove isolated vertices.
        iso = 0
        for v, b in bits(mask):
            if not (adj[v] & mask):
                iso |= b
        mask &= ~iso
        if not mask:
            memo[mask] = 0
            return 0
        # Leaf rule: some optimum contains the leaf's neighbour.
        for v, b in bits(mask):
            nb = adj[v] & mask
            if nb and not (nb & (nb - 1)):
                u = nb.bit_length() - 1
                ans = 1 + mvc(mask & ~((1 << u) | b))
                memo[mask] = ans
                return ans
        comps = components(mask)
        if len(comps) > 1:
            ans = sum(mvc(c) for c in comps)
            memo[mask] = ans
            return ans
        ub = greedy(mask)
        lb = matching_lb(mask)
        if lb >= ub:
            memo[mask] = ub
            return ub
        # Branch on a maximum-degree vertex: take it, or take all neighbours.
        v = max((x for x, _ in bits(mask)), key=lambda x: (adj[x] & mask).bit_count())
        nb = adj[v] & mask
        deg = nb.bit_count()
        branches = [(1, mask & ~(1 << v)), (deg, mask & ~((1 << v) | nb))]
        branches = sorted((cost + matching_lb(child), cost, child)
                          for cost, child in branches)
        best = ub
        for bound, cost, child in branches:
            if bound < best:
                val = cost + mvc(child)
                if val < best:
                    best = val
                    if best <= lb:
                        break
        memo[mask] = best
        return best

    return mvc((1 << n) - 1) if n else 0

def solve_text(data):
    it = iter(data.split())
    try:
        t = int(next(it))
    except StopIteration:
        return ""
    out = []
    for _ in range(t):
        n, m = int(next(it)), int(next(it))
        edges = [(int(next(it)), int(next(it))) for _ in range(m)]
        out.append(str(solve_one(n, edges)))
    return "\n".join(out)

def main():
    paths = sorted(glob.glob("/input/*.in"))
    if paths:
        os.makedirs("/output", exist_ok=True)
        for p in paths:
            name = os.path.basename(p)[:-3] + ".out"
            with open(p) as fh:
                result = solve_text(fh.read())
            with open(os.path.join("/output", name), "w") as fh:
                fh.write(result + ("\n" if result else ""))
    else:
        result = solve_text(sys.stdin.read())
        if result:
            print(result)

if __name__ == "__main__":
    main()
