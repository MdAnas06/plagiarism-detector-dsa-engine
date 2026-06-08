def naive_word_similarity(original, submitted):
    """
    Improved naive plagiarism detection using word overlap
    """

    original_words = original.split()
    submitted_words = submitted.split()

    if len(submitted_words) == 0:
        return 0

    match_count = 0

    # convert original to set for faster lookup
    original_set = set(original_words)

    for word in submitted_words:
        if word in original_set:
            match_count += 1

    similarity = (match_count / len(submitted_words)) * 100
    return similarity


def naive_phrase_match(original, submitted, window_size=3):
    """
    Checks matching phrases using sliding window
    """

    original_words = original.split()
    submitted_words = submitted.split()

    original_phrases = set()

    # build phrase set from original
    for i in range(len(original_words) - window_size + 1):
        phrase = " ".join(original_words[i:i+window_size])
        original_phrases.add(phrase)

    matches = 0

    # check submitted phrases
    for i in range(len(submitted_words) - window_size + 1):
        phrase = " ".join(submitted_words[i:i+window_size])
        if phrase in original_phrases:
            matches += 1

    return matches