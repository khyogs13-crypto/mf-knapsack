#!/usr/bin/env python3
"""0/1 knapsack batch solver — exact, fast, standard library only.

Reads one batch file from /input/<id>.in (the only file in /input) and
writes one answer per case to /output/<id>.out.

For every case the solver picks, case by case, the cheapest exact method
the case's shape allows:

  * every usable item fits  -> the answer is the sum of the values;
  * small capacity (n * W small)  -> DP over capacities;
  * small total value (n * sumV small) -> DP over values (min weight);
  * few items (n <= 30) -> meet in the middle;
  * anything else (cannot happen under the brief's guarantees, kept as a
    safety net) -> an exact Pareto-frontier pass.

The capacity DP and the value DP both run their inner sweep as a single
list comprehension over a zipped pair of slices (or, for tiny capacities,
as a plain descending loop, which wins there by avoiding the slice
copies).  All choices are deterministic: two runs print the same bytes.
"""

import os
from bisect import bisect_right

CAP_LIMIT = 2_000_000      # max n * (W + 1) for the capacity DP
VAL_LIMIT = 2_000_000      # max n * (sumV + 1) for the value DP
LOOP_MAX_W = 400           # use the plain loop at or below this capacity


def _cap_dp(items, cap):
    """Max value with total weight <= cap.  items all have 0 < w <= cap."""
    dp = [0] * (cap + 1)
    if cap <= LOOP_MAX_W:
        for wt, val in items:
            for w in range(cap, wt - 1, -1):
                cand = dp[w - wt] + val
                if cand > dp[w]:
                    dp[w] = cand
    else:
        for wt, val in items:
            # dp[wt + i] = max(old dp[wt + i], old dp[i] + val).
            # zip() reads the old list while the comprehension builds the
            # new tail, so no item is ever used twice.
            dp[wt:] = [a if a >= b + val else b + val
                       for a, b in zip(dp[wt:], dp)]
    return dp[cap]


def _val_dp(items, cap, total_value):
    """Min weight to reach each value; answer is the largest value whose
    min weight fits in cap.  items all have value > 0."""
    inf = 1 << 62
    dp = [inf] * (total_value + 1)
    dp[0] = 0
    for wt, val in items:
        dp[val:] = [a if a <= b + wt else b + wt
                    for a, b in zip(dp[val:], dp)]
    for v in range(total_value, -1, -1):
        if dp[v] <= cap:
            return v
    return 0


def _mitm(items, cap):
    """Meet in the middle.  items all have 0 < w <= cap; len(items) <= 30."""
    half = len(items) // 2
    left, right = items[:half], items[half:]

    def subsets(part):
        pairs = [(0, 0)]
        for wt, val in part:
            pairs += [(w + wt, v + val) for w, v in pairs if w + wt <= cap]
        return pairs

    r_pairs = subsets(right)
    r_pairs.sort()
    # Keep, for each weight, only the best value seen so far: after this
    # pass the kept weights are increasing and so are their values.
    rw = []
    rv = []
    best = -1
    for w, v in r_pairs:
        if v > best:
            best = v
            rw.append(w)
            rv.append(v)

    ans = 0
    for w, v in subsets(left):
        i = bisect_right(rw, cap - w) - 1
        if i >= 0 and v + rv[i] > ans:
            ans = v + rv[i]
    return ans


def _frontier(items, cap):
    """Exact Pareto frontier: the list of (weight, value) pairs no other
    pair beats, kept sorted by weight with strictly increasing values.
    Safety net for shapes the brief says never occur."""
    frontier = [(0, 0)]
    for wt, val in items:
        shifted = [(w + wt, v + val) for w, v in frontier if w + wt <= cap]
        merged = []
        i = j = 0
        n_old, n_new = len(frontier), len(shifted)
        while i < n_old or j < n_new:
            if j == n_new or (i < n_old and frontier[i][0] <= shifted[j][0]):
                cand = frontier[i]
                i += 1
            else:
                cand = shifted[j]
                j += 1
            if not merged or cand[1] > merged[-1][1]:
                merged.append(cand)
        frontier = merged
    return frontier[-1][1] if frontier else 0


def solve_case(raw_items, cap):
    """raw_items: list of (weight, value) as read.  Returns the max value."""
    items = []
    total_w = 0
    total_v = 0
    for w, v in raw_items:
        if w <= cap and v > 0:
            items.append((w, v))
            total_w += w
            total_v += v
    if not items:
        return 0
    if total_w <= cap:
        return total_v

    n = len(items)
    cap_cost = n * (cap + 1)
    val_cost = n * (total_v + 1)
    # Meet in the middle costs about 2 ** (n / 2) subset pairs per half,
    # each pair handled by a plain Python loop, so weigh it ~16x a
    # comprehension cell.
    mitm_cost = (1 << (n // 2)) + (1 << (n - n // 2))
    mitm_cost *= 16

    if cap_cost <= CAP_LIMIT and cap_cost <= val_cost \
            and cap_cost <= mitm_cost:
        return _cap_dp(items, cap)
    if val_cost <= VAL_LIMIT and val_cost <= mitm_cost:
        return _val_dp(items, cap, total_v)
    if n <= 30:
        return _mitm(items, cap)
    return _frontier(items, cap)


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = [name for name in os.listdir(in_dir) if name.endswith(".in")]
    names.sort()
    in_path = os.path.join(in_dir, names[0])
    case_id = names[0][:-3]

    with open(in_path, "rb") as fh:
        nums = list(map(int, fh.read().split()))

    pos = 0
    t = nums[pos]
    pos += 1
    answers = []
    for _ in range(t):
        n, cap = nums[pos], nums[pos + 1]
        pos += 2
        raw = []
        for _ in range(n):
            raw.append((nums[pos], nums[pos + 1]))
            pos += 2
        answers.append(str(solve_case(raw, cap)))

    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, case_id + ".out"), "w") as fh:
        fh.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
