def build_lps(pattern):
    """
    Longest Prefix Suffix array
    """
    lps = [0] * len(pattern)

    length = 0
    i = 1

    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1

    return lps


def kmp_search(text, pattern):
    """
    Returns number of occurrences of pattern in text
    """
    if not pattern or not text:
        return 0

    lps = build_lps(pattern)

    i = 0  # text index
    j = 0  # pattern index
    matches = 0

    while i < len(text):
        if text[i] == pattern[j]:
            i += 1
            j += 1

            if j == len(pattern):
                matches += 1
                j = lps[j - 1]

        else:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1

    return matches


def kmp_similarity(original, submitted):
    """
    Checks how many submitted patterns exist in original text
    """
    submitted_words = submitted.split()
    original_text = original

    window_size = 4  # 4-word pattern matching

    matches = 0
    total = 0

    for i in range(len(submitted_words) - window_size + 1):
        pattern = " ".join(submitted_words[i:i+window_size])
        total += 1

        if kmp_search(original_text, pattern) > 0:
            matches += 1

    return (matches / total) * 100 if total > 0 else 0