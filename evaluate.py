
import csv
import re

from retrieval import collection, search


def words(text):
    return set(re.findall(r"\w+", text.lower()))


def keyword_search(question, k=3):
    data = collection.get()
    scored = []
    for text, meta in zip(data["documents"], data["metadatas"]):
        score = len(words(question) & words(text))
        scored.append({"source": meta["source"], "page": meta["page"], "score": score})
    return sorted(scored, key=lambda hit: hit["score"], reverse=True)[:k]


def is_hit(row, hits):
    expected = (row["expected_source"], int(row["expected_page"]))
    return expected in [(hit["source"], hit["page"]) for hit in hits]


with open("tests/questions.csv", newline="", encoding="utf-8-sig") as f:
    rows = list(csv.DictReader(f))

for name, method in [("keyword", keyword_search), ("embedding", search)]:
    for language in ["en", "hi"]:
        group = [r for r in rows if r["language"] == language and r["expected_source"] != "NONE"]
        top1 = sum(is_hit(r, method(r["question"], 1)) for r in group)
        top3 = sum(is_hit(r, method(r["question"], 3)) for r in group)
        print(f"{name:10} {language}  top-1: {top1}/{len(group)}  top-3: {top3}/{len(group)}")

print("\nBest embedding score per question:")
for r in rows:
    print(search(r["question"], 1)[0]["score"], r["expected_source"], "|", r["question"])
