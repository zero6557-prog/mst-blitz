import gc
import os

# No reference cycles are created anywhere below (tuples/lists of ints
# only), so the cyclic collector can only cost time; switch it off.
gc.disable()


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n = nums[0]
    edges = list(zip(nums[4::3], nums[2::3], nums[3::3]))
    edges.sort()
    par = list(range(n))
    sz = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        if u == v:
            continue
        while par[u] != u:
            par[u] = par[par[u]]
            u = par[u]
        while par[v] != v:
            par[v] = par[par[v]]
            v = par[v]
        if u != v:
            if sz[u] < sz[v]:
                u, v = v, u
            par[v] = u
            sz[u] += sz[v]
            total += w
            taken += 1
            if taken == need:
                break
    ans = total if taken == need else -1
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + name[:-3] + ".out", "w") as f:
        f.write(str(ans))
        f.write("\n")


if __name__ == "__main__":
    main()
