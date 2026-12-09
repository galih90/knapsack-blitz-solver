"""0/1 Knapsack Blitz -- exact solver (Python 3.13, standard library only).

Reads one batch of cases from /input/<id>.in and writes one answer per case
to /output/<id>.out. Deterministic, no network, no randomness.

Method choice per case (all exact):
  * every usable item fits  -> sum of values (O(n));
  * DP over capacities       -> when n * W is smallest;
  * DP over values           -> when n * total_value is smallest;
  * meet in the middle       -> when n <= 34 and both DPs are too big;
  * Pareto-frontier merge    -> fallback, exact for any case.
The DP loops are single list comprehensions per item, which is the fastest
pure-Python shape for this (benchmarked against map/max and walrus forms).
"""

import os
from bisect import bisect_right

INF = 10 ** 30


def dp_over_capacity(items, W):
    """Maximum value with capacity W; work is about n * W steps."""
    dp = [0] * (W + 1)
    for w, v in items:
        # new[c] = max(old[c], old[c - w] + v). The slice copies are taken
        # before the assignment, so the comprehension only reads old values.
        dp[w:] = [a if a >= b + v else b + v for a, b in zip(dp[w:], dp)]
    return dp[W]


def dp_over_value(items, W, total_value):
    """Maximum value; dp[v] is the minimum weight achieving value v."""
    dp = [INF] * (total_value + 1)
    dp[0] = 0
    for w, v in items:
        dp[v:] = [a if a <= b + w else b + w for a, b in zip(dp[v:], dp)]
    for ans in range(total_value, -1, -1):
        if dp[ans] <= W:
            return ans
    return 0


def meet_in_the_middle(items, W):
    """Exact solver for small n: split in half, enumerate both subset sums,
    prune the first half to its Pareto frontier, binary-search the second."""
    n = len(items)
    half = n // 2

    def subsets(part):
        sums = [(0, 0)]
        for w, v in part:
            sums += [(sw + w, sv + v) for sw, sv in sums if sw + w <= W]
        return sums

    first = subsets(items[:half])
    second = subsets(items[half:])
    first.sort()  # by weight, then value
    best_w = []
    best_v = []
    best = -1
    for w, v in first:
        if v > best:  # keep only weights whose value beats every lighter one
            best = v
            best_w.append(w)
            best_v.append(v)
    ans = 0
    for w, v in second:
        i = bisect_right(best_w, W - w) - 1
        if i >= 0:
            total = v + best_v[i]
            if total > ans:
                ans = total
    return ans


def pareto_frontier(items, W):
    """Exact general fallback: keep the nondominated (weight, value) pairs,
    merged item by item. Used only when no bound above applies."""
    pairs = [(0, 0)]
    for w, v in items:
        cand = pairs + [(pw + w, pv + v) for pw, pv in pairs if pw + w <= W]
        cand.sort()
        pairs = []
        best = -1
        for pw, pv in cand:
            if pv > best:
                best = pv
                pairs.append((pw, pv))
    return pairs[-1][1] if pairs else 0


def solve_case(items, W, total_weight, total_value):
    """items: usable (weight <= W, value > 0) items only."""
    n = len(items)
    if n == 0:
        return 0
    if total_weight <= W:
        return total_value
    cost_cap = n * W if W <= 2000000 else None
    cost_val = n * total_value if total_value <= 2000000 else None
    cost_mitm = (1 << (n // 2)) + (1 << (n - n // 2)) if n <= 34 else None
    if (cost_cap is not None
            and (cost_val is None or cost_cap <= cost_val)
            and (cost_mitm is None or cost_cap <= cost_mitm)):
        return dp_over_capacity(items, W)
    if cost_val is not None and (cost_mitm is None or cost_val <= cost_mitm):
        return dp_over_value(items, W, total_value)
    if cost_mitm is not None:
        return meet_in_the_middle(items, W)
    return pareto_frontier(items, W)


def main():
    names = os.listdir("/input")
    in_name = names[0]
    with open(os.path.join("/input", in_name), "rb") as f:
        data = f.read()
    out = []
    nums = list(map(int, data.split()))
    if nums:
        idx = 1
        for _ in range(nums[0]):
            n_in = nums[idx]
            W = nums[idx + 1]
            idx += 2
            items = []
            total_weight = 0
            total_value = 0
            for _ in range(n_in):
                w = nums[idx]
                v = nums[idx + 1]
                idx += 2
                if v > 0 and w <= W:  # zero-value and overweight items never help
                    items.append((w, v))
                    total_weight += w
                    total_value += v
            out.append(str(solve_case(items, W, total_weight, total_value)))
    os.makedirs("/output", exist_ok=True)
    stem = os.path.splitext(in_name)[0]
    with open(os.path.join("/output", stem + ".out"), "w") as f:
        f.write("\n".join(out) + ("\n" if out else ""))


if __name__ == "__main__":
    main()
