import random

def rows_for(judge, n_rows, subset_size=20):
    blocks_per_shuffle = n_rows // subset_size          # 5 judges per shuffle
    shuffle_id, block = divmod(judge, blocks_per_shuffle)

    rows = list(range(n_rows))
    random.Random(1000 + shuffle_id).shuffle(rows)       # same shuffle for its 5 judges

    subset = rows[block * subset_size:(block + 1) * subset_size]
    # Repeating rows doesn't change a nearest-visit judge; this just fills the list to n_rows.
    return [subset[i % subset_size] for i in range(n_rows)]
