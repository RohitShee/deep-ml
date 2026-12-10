# --- cell 1 ---
import math
from collections import defaultdict

ORDER = 5  # context = previous ORDER-1 characters


def train(text: str):
    """Count every character following every context of length 0..ORDER-1."""
    counts = defaultdict(lambda: defaultdict(int))
    for i, ch in enumerate(text):
        for k in range(ORDER):              # context lengths 0..ORDER-1
            if i - k < 0:
                break
            counts[text[i - k:i]][ch] += 1
    # ctx -> (followers, total count, number of distinct followers)
    table = {ctx: (dict(f), sum(f.values()), len(f)) for ctx, f in counts.items()}
    return {"vocab": sorted(set(text)), "table": table}


def _prob(model, ctx: str, ch: str) -> float:
    """Witten-Bell interpolation: mix each order with the next-shorter context."""
    p = 1.0 / (len(model["vocab"]) + 1)     # base: uniform + one slot for unseen chars
    table = model["table"]
    for k in range(0, len(ctx) + 1):        # shortest context first, then longer
        h = ctx[len(ctx) - k:]
        if h not in table:
            break                           # longer contexts are unseen too
        followers, total, distinct = table[h]
        p = (followers.get(ch, 0) + distinct * p) / (total + distinct)
    return p


def logprob(model, seq: str):
    """One natural-log probability per character of seq: log p(seq[i] | seq[:i])."""
    out = []
    for i, ch in enumerate(seq):
        ctx = seq[max(0, i - (ORDER - 1)):i]
        out.append(math.log(_prob(model, ctx, ch)))
    return out