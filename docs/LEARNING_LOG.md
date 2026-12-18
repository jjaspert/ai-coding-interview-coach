# Learning Log

Keep this file human-written as much as possible. It is evidence that you understand the project.

## Entry template

### Date

**What I built**

Write 2–5 sentences.

**CS concept practiced**

Examples: hash maps, heaps, BFS, API design, SQL indexes, embeddings.

**What confused me**

Write the part that was not obvious.

**What I learned**

Explain it in your own words.

**Complexity / tradeoff**

State relevant time/space complexity or design tradeoffs.

---

## Starter note

The first implementation uses a hash map for Two Sum. The goal is to understand why the lookup-based approach improves on the naive nested-loop solution before adding more advanced AI features.

## 2026-12-18 — Student workspace (assistant implementation notes)

**What was built:** Added a separate student-editable Two Sum exercise with a typed solve function and a workspace smoke test. The exercise is intentionally unsolved.

**CS concepts:** Function contracts, separation of concerns, type hints, and testing.

**What was learned:** A workspace test should accept an unfinished exercise without requiring the student to keep it unfinished. The actual runner tests remain separate.

**Complexity / tradeoff:** The workspace adds no algorithmic overhead. A brute-force Two Sum solution takes O(n²) time and O(1) auxiliary space; a hash-map approach takes expected O(n) time and O(n) space. The smoke test is not a full correctness check.

**Verification:** Six pytest tests passed and Python compilation passed locally against a starter snapshot whose Git blob hashes matched the repository. No lint tool was installed or configured.

**Next:** Add CLI selection and execution of trusted local student solutions; do not expose arbitrary code execution through a web API.
