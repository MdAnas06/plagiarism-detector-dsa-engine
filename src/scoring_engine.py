def compute_final_score(naive, kmp, rk):
    """
    Weighted plagiarism score
    """

    final_score = (0.4 * naive) + (0.3 * kmp) + (0.3 * rk)
    return final_score


def generate_report(naive, kmp, rk):
    """
    Creates a structured plagiarism report
    """

    final_score = compute_final_score(naive, kmp, rk)

    report = f"""
================ PLAGIARISM REPORT ================

Naive Similarity        : {naive:.2f}%
KMP Similarity          : {kmp:.2f}%
Rabin-Karp Similarity   : {rk:.2f}%

---------------------------------------------------
FINAL WEIGHTED SCORE    : {final_score:.2f}%

---------------------------------------------------
STATUS:
"""

    if final_score < 30:
        report += "LOW PLAGIARISM (SAFE CONTENT)"
    elif final_score < 70:
        report += "MODERATE PLAGIARISM (REVIEW REQUIRED)"
    else:
        report += "HIGH PLAGIARISM (COPY DETECTED)"

    return report