from src.file_handler import load_documents
from src.naive_match import naive_word_similarity
from src.kmp import kmp_similarity
from src.rabin_karp import rabin_karp_similarity
from src.shingling import create_shingles, jaccard_similarity
from src.tfidf import tfidf_similarity
from src.evidence_extractor import extract_evidence
from src.scoring_engine import generate_report
from src.html_report import generate_html_report
from src.pdf_report import generate_pdf_report


def run_engine(original, submitted):

    naive = naive_word_similarity(original, submitted)
    kmp = kmp_similarity(original, submitted)
    rk = rabin_karp_similarity(original, submitted)

    orig_shingles = set(create_shingles(original, k=3))
    sub_shingles = set(create_shingles(submitted, k=3))
    shingle = jaccard_similarity(orig_shingles, sub_shingles)

    tfidf = tfidf_similarity(original, submitted)

    evidence = extract_evidence(original, submitted)

    final_score = (0.4 * naive) + (0.2 * kmp) + (0.2 * rk) + (0.2 * tfidf)

    report = generate_report(naive, kmp, rk)

    return naive, kmp, rk, shingle, tfidf, evidence, final_score, report


def main():

    # ✅ EVERYTHING IS DEFINED HERE
    original, submitted = load_documents(
        "documents/original.txt",
        "documents/submitted.txt"
    )

    naive, kmp, rk, shingle, tfidf, evidence, final_score, report = run_engine(
        original, submitted
    )

    print("\n================ PLAGIARISM REPORT ================\n")
    print(report)

    print("\n[SHINGLING]")
    print(f"{shingle:.2f}%")

    print("\n[TF-IDF]")
    print(f"{tfidf:.2f}%")

    print("\n--- EVIDENCE ---")
    for i, e in enumerate(evidence[:15], 1):
        print(f"{i}. {e}")

    print("\n====================================================\n")

    # ✅ HTML REPORT (FIXED)
    print(generate_html_report(original, submitted, evidence, final_score))

    # ✅ PDF REPORT
    print(generate_pdf_report(final_score, evidence))


if __name__ == "__main__":
    main()
    
    