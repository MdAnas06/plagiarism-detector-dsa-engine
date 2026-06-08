def create_shingles(text, k=3):
    """
    Convert text into k-word shingles
    """

    words = text.split()
    shingles = []

    for i in range(len(words) - k + 1):
        shingle = " ".join(words[i:i + k])
        shingles.append(shingle)

    return shingles


def jaccard_similarity(set1, set2):
    """
    Jaccard similarity between two sets
    """

    if not set1 and not set2:
        return 0

    intersection = len(set1.intersection(set2))
    union = len(set1.union(set2))

    return (intersection / union) * 100

