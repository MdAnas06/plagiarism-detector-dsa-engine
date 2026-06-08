def rabin_karp_search(text, pattern):
    """
    Rabin-Karp string matching using rolling hash
    Returns number of matches
    """

    if not text or not pattern:
        return 0

    d = 256          # number of characters
    q = 101          # prime number for hashing

    m = len(pattern)
    n = len(text)

    if m > n:
        return 0

    p_hash = 0  # pattern hash
    t_hash = 0  # text window hash
    h = 1

    matches = 0

    # value of h = pow(d, m-1) % q
    for i in range(m - 1):
        h = (h * d) % q

    # initial hash calculation
    for i in range(m):
        p_hash = (d * p_hash + ord(pattern[i])) % q
        t_hash = (d * t_hash + ord(text[i])) % q

    # sliding window
    for i in range(n - m + 1):

        # check hash match
        if p_hash == t_hash:
            # confirm actual string match (avoid collision)
            if text[i:i+m] == pattern:
                matches += 1

        # compute next window hash
        if i < n - m:
            t_hash = (d * (t_hash - ord(text[i]) * h) + ord(text[i + m])) % q

            # handle negative hash
            if t_hash < 0:
                t_hash += q

    return matches


def rabin_karp_similarity(original, submitted):
    """
    Computes similarity using rolling hash pattern matching
    """

    submitted_words = submitted.split()
    window_size = 4

    total = 0
    matches = 0

    for i in range(len(submitted_words) - window_size + 1):
        pattern = " ".join(submitted_words[i:i+window_size])
        total += 1

        if rabin_karp_search(original, pattern) > 0:
            matches += 1

    return (matches / total) * 100 if total > 0 else 0

