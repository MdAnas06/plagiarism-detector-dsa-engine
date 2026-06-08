import re

def clean_text(text):
    """
    Cleans raw text for plagiarism detection.
    Steps:
    - convert to lowercase
    - remove punctuation
    - remove extra spaces
    """

    # 1. lowercase
    text = text.lower()

    # 2. remove punctuation
    text = re.sub(r'[^\w\s]', '', text)

    # 3. remove extra spaces
    text = re.sub(r'\s+', ' ', text)

    # 4. strip leading/trailing spaces
    text = text.strip()

    return text


def tokenize_sentences(text):
    """
    Splits text into sentences (basic approach)
    """
    sentences = re.split(r'[.!?]', text)
    return [s.strip() for s in sentences if s.strip()]


def tokenize_words(text):
    """
    Splits text into words
    """
    return text.split()