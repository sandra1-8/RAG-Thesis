# Week 1 Learning Log

**Project:** Robustness of RAG under controlled document corruption
**Week goal:** Python basics, a hand-built retriever, metrics, JSON, Git
**Status:** Complete. Next: Week 2 (real HotpotQA, BM25)

---

## 1. Summary

Built a toy retrieval system from scratch, evaluated it with three metrics, and ran my first clean-vs-corrupted comparison. Code is backed up on GitHub.

| Day | Topic | Output |
|---|---|---|
| 1 | Word-overlap retriever, Recall@k | `day1.py` |
| 2 | Lists, dicts, functions, comprehensions | `precision_at_k`, `mrr` |
| 3 | JSON, pooled corpus, sentence-level IDs | `retrieval.py`, `data_utils.py` |
| 4 | Regex tokenizing, seeded typo generator | `tokenize`, `char_swap` |
| 5 | Git, `.gitignore`, GitHub | repo + `requirements.txt` |
| 6 | `TinyIndex` (precomputed IDF), timing | clean vs noisy comparison |

---

## 2. Concepts

### Retrieval
- A retriever scores every passage against the question, sorts, and returns the top k.
- Score of 0 in the top k means the retriever ran out of real matches and is only filling slots.

### Metrics (definitions fixed for the thesis)
| Metric | Definition |
|---|---|
| Recall@k | gold passages in top k / total gold passages |
| Precision@k | gold passages in top k / **k** (not / number returned) |
| MRR | 1 / rank of the first gold passage (0 if none) |

Why divide by k: dividing by the number returned rewards a retriever for returning less. A fixed budget treats all configurations equally.

### IDF (rare words matter more)
- `idf(word) = log((n+1) / (df+1)) + 1`
- `df` = number of passages containing the word; `n` = corpus size.
- `1/df` is too extreme (100x gap between rare and common). `log` gives about 3x, so rare words count more without dominating.

### Gold vs corpus
- The corpus is what the retriever sees. The gold set and `meta` are the answer key, used only for grading.
- Corpus IDs are `Title_sentenceIndex` (e.g. `Paris_0`) so evidence is checked at sentence level.

---

## 3. Experiments and findings

### Same ranking, different k
q2 ("Which city is the capital of Germany?"): the distractor `Berlin_1` outranks gold `Berlin_0`.
- Recall@1 = 0.0, Recall@2 = 1.0, MRR = 0.5.
- Recall@3 alone hides the problem. Report several metrics.

### Corruption changes scores of other passages
Adding 4 corrupted passages (2 duplicates, 2 typo versions) to the 5-passage corpus:

| Effect | Evidence |
|---|---|
| IDF distortion | Gold `Paris_0` score fell 3.79 → 3.61 |
| Slot crowding | Duplicate took a top-3 slot |
| Corpus-growth effect | `Berlin_1` rose 3.79 → 4.30 although no new passage contains `city` (n grew 5 → 9) |
| Tie dependence | `Paris_0` and its duplicate tied; gold won only by insertion order |

Implications for the thesis:
- Use matched controls to separate corruption effects from corpus-size effects (proposal 4.2).
- Fix and document a tie-break rule, e.g. sort by `(-score, doc_id)`.

### Different scorers react differently
The same corruption flipped results for the old `1/df` scorer but not for `TinyIndex`. This is why the thesis compares several retrievers.

### Speed (1000 searches)
| Test | Time |
|---|---|
| TinyIndex, 5 passages | 0.012 s |
| TinyIndex, 2000 passages | 1.75 s |
| Old `retrieve`, 2000 passages | 22.0 s (about 12.6x slower) |
| Index build (once) | 0.016 s |

Precompute once, reuse many times. `TinyIndex` still scans every passage; real libraries use an inverted index.

---

## 4. Mistakes and lessons

| Mistake | Lesson |
|---|---|
| `.replace("is", "")` turned `thesis` into `thes` | Split into words first, then filter whole words |
| Label said Recall@3 while k=1 | Take labels from one variable `K` |
| Divided by corpus size for precision | Precision only looks at the top k |
| Gold built outside the question loop | Build gold per question |
| Extra questions overwrote `Paris_0` | Corrupted variants need their own IDs (`Paris_0_dup1`) |
| Day 1 test code ran on import | Libraries: functions only. Use `if __name__ == "__main__":` |
| Timing loop printed 2000 times | Never print inside a timed loop; compare identical work |
| Function with `if k != 0:` returned `None` | Return a value on every path |
| `char_swap` crashed on short words | Guard edge cases first |

---

## 5. Reproducibility habits

- Random choices use `random.Random(seed)` so the corrupted corpus is identical on every run. Seed 42 and seed 7 each repeat themselves, and they differ from each other.
- Relative paths via `Path(__file__)`, never absolute ones.
- `venv/` is not committed. `requirements.txt` rebuilds it on the lab PC.
- Corruption records (`meta`) are stored separately from the passage text.

---

## 6. Git workflow

```
git add .
git commit -m "what changed"
git push
git log --oneline
```
`add` stages, `commit` saves a snapshot, `push` uploads. Push at the end of every session.

---

## 7. Open questions

- [ ] `TinyIndex`: re-read `__init__` vs `search` (two phases)
- [ ] University network: are downloads blocked? Lab GPU details?
- [ ] Which tie-break rule do I adopt?

---

## 8. Thesis connections

- WP1: pooled corpus, sentence-level gold mapping (done in miniature)
- WP3: duplicate and lexical-error generators started; `meta` structure designed
- WP4: metrics implemented; clean vs noisy comparison pattern established

## 9. Next week

Real HotpotQA, pooled corpus from a few hundred questions, `rank_bm25`, dev/eval split with a fixed seed, pandas result tables.
