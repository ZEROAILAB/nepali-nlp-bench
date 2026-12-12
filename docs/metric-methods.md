# Metric methods and interpretation

This package implements edit-distance metrics and exact match. It does not define an official Nepali benchmark set or run models.

## Levenshtein distance

For sequences (r) and (h), Levenshtein distance (D(r,h)) is the minimum number of insertions, deletions, and substitutions that transform one sequence into the other. The dynamic-programming recurrence is

\[
D_{i,j}=\min(D_{i-1,j}+1,\;D_{i,j-1}+1,\;D_{i-1,j-1}+[r_i\ne h_j]).
\]

The implementation keeps only the previous and current rows, so auxiliary memory is linear in the shorter sequence length; time is proportional to (|r||h|).

## Character and word error rate

Character error rate uses Python Unicode code points after the selected normalization form:

\[
\mathrm{CER}=\frac{D(r,h)}{|r|}.
\]

Word error rate applies the same distance to whitespace-separated tokens. Punctuation remains attached; tokenization is not linguistic segmentation. For a corpus, the code aggregates edits and reference lengths before division, rather than averaging sentence rates:

\[
\mathrm{CER}_{corpus}=\frac{\sum_k D(r_k,h_k)}{\sum_k |r_k|}.
\]

When both reference and hypothesis are empty, the rate is 0; with an empty reference and non-empty hypothesis it is infinity in Python and `null` in the CLI JSON output. Exact match uses normalized string equality and does not collapse whitespace.

```mermaid
flowchart LR
  J[JSONL reference / hypothesis] --> V[Validate record types]
  V --> N[Unicode normalization]
  N --> C[Code-point edit distance]
  N --> W[Whitespace-token edit distance]
  N --> X[Exact normalized equality]
  C --> A[Aggregate edits / reference units]
  W --> A
  X --> Q[Exact-match fraction]
  A --> R[JSON report + protocol]
  Q --> R
```

## Interpretation checklist

Before comparing scores, align dataset version, language variety, reference policy, normalization, punctuation, whitespace, unit definition, split, and aggregation. Report empty-reference cases and sample count. CER in code points is not grapheme-aware; a visually perceived Devanagari character may comprise multiple code points. The smoke example is not a benchmark result.
