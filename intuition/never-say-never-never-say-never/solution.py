def next_chances(counts):
    # counts[i]: how often letter i came after a "t" in training
    # letters, in order: a, e, h, i, o, u
    # return one chance per letter
    chance =[]
    total_count = sum(counts)
    n = len(counts)
    for count in counts:
        chance.append((count+1)/(total_count+n))
    return chance
