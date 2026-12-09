# RAG Failure Analysis

## 1. Baseline Evaluation

- Total questions: 10
- Answerable questions: 6
- Unanswerable questions: 4
- Passed: 4
- Failed: 6
- Strict evaluation accuracy: 40%

## 2. Individual Failure Analysis

| Test | Expected Page | Returned Pages | Failure Type |
|---|---|---|---|
| 1 | 2 | 1, 2, 4 | Generation pipeline – extra citations |
| 2 | 4 | 4, 8 | Generation pipeline – extra citations |
| 3 | 5 | 5, 8 | Generation pipeline – extra citations |
| 4 | 6 | 1, 6, 8 | Generation pipeline – extra citations |
| 5 | 7 | 2, 7, 8 | Generation pipeline – extra citations |
| 6 | 8 | 4, 8 | Generation pipeline – extra citations |

## 3. Root Cause

The retrieval pipeline successfully retrieved the expected source pages. However, the response-generation pipeline returned all retrieved page numbers instead of only the pages supporting the answer.

No retrieval failures were observed.

## 4. Fix Applied

- Updated the system prompt to require relevant source citations.
- Enabled structured JSON output.
- Added a Pydantic GroundedAnswer model.
- Validated cited pages against retrieved pages.
- Removed unrelated citations by using model-selected supporting pages.
- Preserved the anti-hallucination refusal behaviour.

## 5. Evaluation After Fix

- Total questions: 10
- Passed: 10
- Failed: 0
- Strict evaluation accuracy: 100%
- Accuracy improvement: 60 percentage points
- Correct refusals: 4/4
- Accurate citations: 6/6
- Observed hallucinations: 0

## 6. Limitations

The evaluation uses a synthetic product manual and a small dataset of ten questions. Citation validation confirms that cited pages were retrieved but does not independently verify that every generated claim is supported.

## 7. Conclusion

The structured output and citation-selection improvements resolved all six observed failures while maintaining correct answers and refusal behaviour across the evaluation dataset.