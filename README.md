# Automated Text Document Intelligence & Keyword Analyzer

A lightweight Natural Language Processing (NLP) text processing utility built in Python. The system ingests raw, unstructured textual documents, applies a regex-driven sanitization pipeline to eliminate syntactic noise, and executes a frequency-distribution analysis matrix to extract defining keywords.

## Computational Architecture
The data pipeline runs through distinct algorithmic processing layers:
1. **Case Normalization:** Converts continuous text blocks to lowercase configurations to eliminate duplicate variant evaluations.
2. **Regex Token Sanitization:** Utilizes regular expressions (`re`) to strip punctuation patterns without compromising standard alphanumeric character grouping.
3. **Stop-Word Noise Filtration:** Implements an array search filter to dynamically strip out grammatical filler terms (e.g., pronouns, prepositions, conjunctions).
4. **Frequency Matrix Compilation:** Leverages the native `Collections` engine optimization patterns to perform statistical counts without performance-heavy manual indexing loops.

## Core Tech Stack
* **Language:** Python 3.13+
* **Standard Libraries:** Collections (Counter), Re (Regular Expressions)

## How To Run Locally

### 1. Clone the Workspace
```bash
git clone [https://github.com/YOUR_USERNAME/text-intelligence-nlp.git](https://github.com/YOUR_USERNAME/text-intelligence-nlp.git)
cd text-intelligence-nlp