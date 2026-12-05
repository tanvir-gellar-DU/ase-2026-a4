# Decision record

Name:
Roll:
Repository URL:

## Baseline

```
questions 50   Recall@10 0.76   MRR 0.67   no-answer 0.60   stale 0.07   0.2 ms/query

slice              n   recall      MRR
bangla             6     1.00     0.83
bangla→english     6     0.00     0.00
banglish           5     0.60     0.50
course_code        5     1.00     0.77
date               5     0.40     0.27
english            8     1.00     1.00
permission         3     1.00     1.00
stale              3     1.00     1.00
table              4     1.00     0.88
```

D1 to D4 below were measured on the original 50 visible questions, each on top of the earlier decisions.

## D1. Tokenizer

| Option | Recall@10 | MRR | Slices that changed |
|--------|----------:|----:|---------------------|
| split (baseline) | 0.76 | 0.67 | none |
| words | 0.77 | 0.67 | date recall +0.10; table MRR −0.06; no-answer 0.60→0.20 |
| stem | 0.77 | 0.67 | same as words; stale-first 0.07→0.04 |
| ngrams | 0.77 | 0.71 | bangla MRR +0.08, course_code MRR +0.13, date +0.10/+0.17; no-answer 0.60→0.00; stale-first 0.07→0.13; 0.6 ms/query |

**I chose:** `stem`
**Because:** TODO (your words)
**What it costs:** TODO (your words)

## D2. Chunking

| Option | Recall@10 | MRR | Slices that changed |
|--------|----------:|----:|---------------------|
| whole (my D1) | 0.77 | 0.67 | none |
| heading | 0.81 | 0.72 | banglish recall +0.20, date recall +0.30, course_code MRR +0.10; no-answer 0.20 |
| heading + add_title | 0.81 | 0.70 | date MRR 0.65 (best); stale slice MRR −0.27; no-answer 0.00 |

With hybrid (D3), add_title off vs on: 0.89/0.72 vs 0.91/0.77.

**I chose:** `heading` + `add_title: true`
**Because:** TODO
**What it costs:** TODO

## D3. Retriever

| Option | Recall@10 | MRR | ms / query | bangla→english recall |
|--------|----------:|----:|-----------:|----------------------:|
| bm25 | 0.81 | 0.70 | 0.2 | 0.00 |
| dense | 0.88 | 0.79 | 18.5 | 0.67 |
| hybrid | 0.91 | 0.77 | 35.1 | 0.50 |

dense: date recall falls to 0.50 (hybrid keeps 1.00). Both dense and hybrid: no-answer 0.00.

**I chose:** `hybrid`
**Because:** TODO
**What it costs:** TODO

## D4. Old notices

| drop_superseded | Recall@10 | stale | Questions that changed (from --misses) |
|-----------------|----------:|------:|----------------------------------------|
| false | 0.91 | 0.09 | misses: q015, q016, q017, q024 |
| true | 0.89 | 0.00 | also loses q031 "CSE 4101 midterm date" (wants IIT-2026-088) |

IIT-2026-117 supersedes IIT-2026-088 but only moves CSE 4115; it says the other midterms in 088 are unchanged.

**I chose:** `drop_superseded: false`
**Because:** TODO

## The club notice (IIT-2026-155)

TODO (your words)

## My 10 new test questions

| qid | question | must find | slice | my final config finds it? |
|-----|----------|-----------|-------|---------------------------|
| s001 | can I install software on the lab computers | IIT-2026-084 | english | yes, rank 1 |
| s002 | শীতকালীন সেমিস্টারের কোর্স নিবন্ধন কবে শেষ | IIT-2026-115 | bangla | yes, rank 1 |
| s003 | winter semester course registration kobe sesh | IIT-2026-115 | banglish | **no** |
| s004 | CSE 4101 makeup class room number | IIT-2026-152 | course_code | yes, rank 1 |
| s005 | CSE 4116 TA recruitment | IIT-2026-066 | course_code | yes, rank 1 |
| s006 | which class is cancelled on 8 April 2026 | IIT-2026-029 | date | yes, rank 1 |
| s007 | রোবটিক্স ক্লাবের বার্ষিক অনুষ্ঠানে নিবন্ধন | IIT-2026-153 | bangla→english | **no** |
| s008 | 5th semester final exam form fill up last date | IIT-2026-056 | english→bangla | **no** |
| s009 | invigilation roster for 3rd semester exam (faculty) | IIT-2026-013 | permission | yes, rank 1 |
| s010 | bus schedule from campus to Mirpur | none | no_answer | **no**: returns results anyway |

The one(s) my final config still gets wrong, and why:

- s003: TODO (top results were IIT-2026-091, 109, 066: English notices; the answer is a Bangla notice)
- s007: TODO (top results were Bangla cultural/sports club notices IIT-2026-003, 055, 076 with the same "বার্ষিক অনুষ্ঠান" template)
- s008: TODO (English question, Bangla notice; top results were English results notices)
- s010: TODO (hybrid always returns something; min_score not used)

## My own test

Two tests in `tests/test_examples.py`:

- `test_partly_replaced_notice_stays_findable`: "CSE 4101 midterm date" must find IIT-2026-088 in the top 10. Fails with `drop_superseded: true` (checked: 088 not returned).
- `test_date_slice_does_not_get_worse`: date slice recall must stay at 1.00. Fails with the baseline config (date recall 0.50 on the 60 questions).

Both pass with the final config: `pytest -q` → 12 passed, 1 skipped (the starter example).

## Final result

Baseline config vs final config, on all 60 questions (50 visible + my 10):

```
questions 60   Recall@10 0.87 (+0.13)   MRR 0.75 (+0.08)   no-answer 0.00 (-0.50)   stale 0.07 (+0.02)   28.1 ms/query

slice              n          recall             MRR
bangla             7    1.00 (+0.00)    1.00 (+0.14)
bangla→english     7    0.43 (+0.43)    0.23 (+0.23)
banglish           6    0.67 (+0.17)    0.58 (+0.17)
course_code        7    1.00 (+0.00)    0.93 (+0.10)
date               6    1.00 (+0.50)    0.58 (+0.19)
english            9    1.00 (+0.00)    1.00 (+0.00)
english→bangla     1    0.00 (+0.00)    0.00 (+0.00)
permission         4    1.00 (+0.00)    1.00 (+0.00)
stale              3    1.00 (+0.00)    0.73 (-0.27)
table              4    1.00 (+0.00)    0.83 (-0.04)
```

On the original 50: Recall@10 0.91 (+0.16), MRR 0.77 (+0.10).

Gate: `BASELINE = 0.870` in `tests/test_retrieval_gate.py` (Recall@10 of the final config on all 60).

## Agent log

| What I asked the agent for | Test or number I checked first | What I checked after |
|----------------------------|--------------------------------|----------------------|
| Run every D1–D4 option and compare with baseline | Baseline report: Recall@10 0.76, MRR 0.67 | Per-slice changes and `--misses` for each option |
| Check what drop_superseded hides | `--misses` with and without it | Read IIT-2026-088 and 117: 117 only moves CSE 4115; q031 lost when hiding |
| Write final choices into config.yaml | Report on chosen config | Recall@10 0.91 on 50 questions |
| Draft 10 new test questions | Each label checked against the notice text | Ranked each with the final config: s003, s007, s008, s010 miss |
| Write my own tests | Confirmed both fail on the old settings | `pytest -q`: 12 passed, 1 skipped |
| Update the recall gate | Recall@10 on 60 questions = 0.870 | `pytest -q` passes |
