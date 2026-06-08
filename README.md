# 🧠 Plagiarism Detection System Using DSA

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![DSA](https://img.shields.io/badge/Data%20Structures-Algorithms-orange)
![Status](https://img.shields.io/badge/Project-Completed-green)
![Type](https://img.shields.io/badge/Type-College%20Project-purple)

---

## 📌 Overview

This project is a **multi-algorithm plagiarism detection system** built using classical Data Structures and Algorithms along with NLP-based text similarity techniques.

It detects plagiarism using multiple layers of analysis:
- Exact string matching
- Pattern matching algorithms
- Fingerprinting techniques
- Semantic similarity scoring

---

## 🎯 Features

- Naive Word Matching
- KMP Algorithm (Efficient pattern matching)
- Rabin-Karp (Hash-based matching)
- Shingling (Document fingerprinting)
- TF-IDF + Cosine Similarity
- Evidence extraction system
- Plagiarism scoring engine
- HTML highlighted report generation
- PDF report generation

---

## 🧠 Algorithms Used

| Algorithm        | Purpose                     | Complexity   |
|----------------|-----------------------------|--------------|
| Naive Matching | Basic word overlap          | O(n²)        |
| KMP            | Pattern searching           | O(n + m)     |
| Rabin-Karp     | Rolling hash matching       | O(n) average |
| Shingling      | Document fingerprinting     | O(n)         |
| TF-IDF         | Semantic similarity         | O(n log n)   |

---

## 🏗️ System Architecture

```
Input Documents
      ↓
Text Preprocessing
      ↓
Multiple DSA Algorithms
(KMP / Rabin-Karp / Naive)
      ↓
Fingerprinting (Shingling)
      ↓
Semantic Analysis (TF-IDF)
      ↓
Evidence Extraction
      ↓
Final Scoring Engine
      ↓
HTML + PDF Report Generation
```

---

## 📂 Project Structure

```
Plagiarism-Detector-String-Matching/
│
├── documents/
│   ├── original.txt
│   ├── submitted.txt
│
├── src/
│   ├── naive_match.py
│   ├── kmp.py
│   ├── rabin_karp.py
│   ├── shingling.py
│   ├── tfidf.py
│   ├── evidence_extractor.py
│   ├── scoring_engine.py
│   ├── html_report.py
│   ├── pdf_report.py
│
├── outputs/
│   ├── report.html
│   ├── report.pdf
│
├── main.py
└── README.md
```

---

## 📊 Sample Output

```
Naive Similarity        : 80.00%
KMP Similarity          : 31.91%
Rabin-Karp Similarity   : 31.91%
Shingling Score         : 75.00%
TF-IDF Score            : 68.00%

FINAL SCORE             : 47.20%
STATUS                  : MODERATE PLAGIARISM
```

---

## 💡 Key Highlights

- Implements multiple DSA algorithms in one system
- Combines exact + probabilistic + semantic matching
- Generates explainable plagiarism reports
- Produces visual HTML output for analysis
- Fully modular and scalable design
- Real-world inspired system architecture

---

## 🧠 Learning Outcomes

- String Matching Algorithms (KMP, Rabin-Karp)
- Hashing techniques
- Sliding window / n-gram processing
- TF-IDF vectorization
- Document similarity systems
- Software architecture design

---

## 👨‍💻 Author

Md Anas
Student Project (DSA + NLP Integration)  
Built for academic and portfolio demonstration purposes.