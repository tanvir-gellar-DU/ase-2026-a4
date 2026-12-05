"""Starter tests. Copy one, change it, and write yours BEFORE asking your agent for code.

Run just this file:  pytest -q tests/test_examples.py
"""
import pytest

from retrieval.metrics import evaluate, load_queries
from retrieval.text import tok_stem, tok_words


# 1. Unit test: check one small function on one input.
def test_words_tokenizer_handles_bangla_digits_and_punctuation():
    assert tok_words("১৫ ডিসেম্বর,") == ["15", "ডিসেম্বর"]
    assert tok_stem("পরীক্ষার") == ["পরীক্ষা"]


# 2. Behaviour test: one question must find one notice near the top.
def test_banglish_midterm_question_finds_the_revised_notice(retriever):
    top3 = [h["doc_id"] for h in retriever.search("CSE 4115 midterm kobe", user_role="student", k=3)]
    assert "IIT-2026-117" in top3


# 3. Slice gate: one type of question must not get worse than a number you choose.
#    Remove the skip line and set MIN to protect a slice you improved.
@pytest.mark.skip(reason="example: set MIN for your slice, then delete this line")
def test_bangla_slice_does_not_get_worse(retriever):
    MIN = 0.90
    bangla = [q for q in load_queries("visible.jsonl") if q["slice"] == "bangla"]
    assert evaluate(retriever, bangla, k=10).recall >= MIN


# ---- My own tests ----

# D4: IIT-2026-117 replaces IIT-2026-088 only for CSE 4115. The other midterm
# dates (e.g. CSE 4101) still live only in 088, so it must stay findable.
# Fails with drop_superseded: true.
def test_partly_replaced_notice_stays_findable(retriever):
    top10 = [h["doc_id"] for h in retriever.search("CSE 4101 midterm date", user_role="student", k=10)]
    assert "IIT-2026-088" in top10


# D1-D3: the date slice went from 0.40 recall (baseline) to 1.00. Keep it there.
def test_date_slice_does_not_get_worse(retriever):
    MIN = 1.0
    dates = [q for q in load_queries("visible.jsonl") if q["slice"] == "date"]
    assert evaluate(retriever, dates, k=10).recall >= MIN
