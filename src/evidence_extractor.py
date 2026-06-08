def extract_evidence(original, submitted, window_size=4):
    """
    Extracts plagiarized phrases from submitted text
    """

    original_words = original.split()
    submitted_words = submitted.split()

    original_phrases = set()

    # build fingerprint of original
    for i in range(len(original_words) - window_size + 1):
        phrase = " ".join(original_words[i:i + window_size])
        original_phrases.add(phrase)

    matched_phrases = []

    # scan submitted text
    for i in range(len(submitted_words) - window_size + 1):
        phrase = " ".join(submitted_words[i:i + window_size])

        if phrase in original_phrases:
            matched_phrases.append(phrase)

    return matched_phrases


def format_evidence_report(matched_phrases):
    """
    Creates readable report of plagiarism evidence
    """

    if not matched_phrases:
        return "\nNo significant matching phrases found."

    report = "\n--- EVIDENCE OF PLAGIARISM ---\n"

    for i, phrase in enumerate(matched_phrases[:20], 1):
        report += f"{i}. {phrase}\n"

    return report