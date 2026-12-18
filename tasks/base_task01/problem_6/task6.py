def check(x: str, file: str):
    counts = {}
    for word in x.lower().split():
        counts[word] = counts.get(word, 0) + 1

    with open(file, 'w') as f:
        for word in sorted(counts):
            f.write(f'{word} {counts[word]}\n')
