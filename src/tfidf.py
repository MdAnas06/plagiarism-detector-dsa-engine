import math
from collections import Counter

def tokenize(text):
    return text.split()


def compute_tf(words):
    tf = Counter(words)
    total = len(words)

    for w in tf:
        tf[w] = tf[w] / total

    return tf


def compute_idf(documents):
    """
    documents = list of token lists
    """
    import math

    idf = {}
    total_docs = len(documents)

    all_words = set([word for doc in documents for word in doc])

    for word in all_words:
        count = sum(1 for doc in documents if word in doc)
        idf[word] = math.log((total_docs + 1) / (count + 1)) + 1

    return idf


def compute_tfidf(tf, idf):
    tfidf = {}

    for word, val in tf.items():
        tfidf[word] = val * idf.get(word, 0)

    return tfidf


def cosine_similarity(vec1, vec2):
    """
    Cosine similarity between two vectors
    """

    all_keys = set(vec1.keys()).union(set(vec2.keys()))

    dot_product = 0
    mag1 = 0
    mag2 = 0

    for k in all_keys:
        v1 = vec1.get(k, 0)
        v2 = vec2.get(k, 0)

        dot_product += v1 * v2
        mag1 += v1 * v1
        mag2 += v2 * v2

    if mag1 == 0 or mag2 == 0:
        return 0

    return (dot_product / (math.sqrt(mag1) * math.sqrt(mag2))) * 100


def tfidf_similarity(text1, text2):
    """
    Main TF-IDF similarity function
    """

    doc1 = tokenize(text1)
    doc2 = tokenize(text2)

    tf1 = compute_tf(doc1)
    tf2 = compute_tf(doc2)

    idf = compute_idf([doc1, doc2])

    vec1 = compute_tfidf(tf1, idf)
    vec2 = compute_tfidf(tf2, idf)

    return cosine_similarity(vec1, vec2)

