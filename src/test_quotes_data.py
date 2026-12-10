"""Integridade do conjunto de citações (src/data/quotes.py)."""
from datetime import date, timedelta

from fastapi.testclient import TestClient

from src.data.quotes import quotes
from src.main import app

client = TestClient(app)

AUTHORS = {"Seneca", "Epictetus", "Marcus Aurelius"}
TRANSLATORS = {
    "Marcus Aurelius": {"George Long"},
    "Epictetus": {"George Long"},
    "Seneca": {"Richard M. Gummere", "Aubrey Stewart"},
}
FIELDS = ["date", "author", "text", "text_en", "work", "work_pt", "loc", "translator"]


def all_days():
    start = date(2024, 1, 1)  # ano bissexto: inclui 29/02
    return [(start + timedelta(days=i)).strftime("%m-%d") for i in range(366)]


def test_one_quote_per_day():
    dates = [q["date"] for q in quotes]
    assert len(dates) == len(set(dates)), "data repetida"
    assert sorted(dates) == all_days()


def test_required_fields():
    for q in quotes:
        for field in FIELDS:
            assert isinstance(q.get(field), str) and q[field].strip(), f"{q.get('date')}: campo {field} vazio"
        assert q["author"] in AUTHORS
        assert q["translator"] in TRANSLATORS[q["author"]], q["date"]


def test_no_duplicate_texts():
    for field in ("text", "text_en"):
        texts = [q[field].strip().lower() for q in quotes]
        assert len(texts) == len(set(texts)), f"{field} repetido"


def test_texts_are_clean():
    for q in quotes:
        for field in ("text", "text_en"):
            t = q[field]
            assert t == t.strip() and "  " not in t, q["date"]
            assert t[0].isupper() or t[0] in "\"'", q["date"]
            assert t[-1] in ".!?\"'", q["date"]


def test_api_returns_source_and_translator():
    for path, key in (("/quote/today", "work_pt"), ("/quote/today/en", "work")):
        data = client.get(path).json()
        q = next(q for q in quotes if q["date"] == data["date"])
        assert data["source"] == f"{q[key]} {q['loc']}"
        assert data["translator"] == q["translator"]


def test_author_search_accepts_portuguese_names():
    for pt, en in (("Sêneca", "Seneca"), ("Epicteto", "Epictetus"), ("Marco Aurélio", "Marcus Aurelius")):
        data = client.get(f"/quotes/{pt}").json()
        assert data and all(q["author"] == en for q in data)
        assert len(data) == len(client.get(f"/quotes/{en}").json())
