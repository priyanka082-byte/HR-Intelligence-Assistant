import csv
import time

from agent import ask

with open("tests/questions.csv", newline="", encoding="utf-8-sig") as f:
    rows = list(csv.DictReader(f))

results = []
for number, row in enumerate(rows, start=1):
    try:
        output = ask(row["question"], "E001")
        answer = output["answer"]
        found = [hit for call in output["tools"] for hit in call.get("found", [])]
    except Exception as error:
        answer, found = f"ERROR: {error}", []

    if answer.startswith("ERROR"):
        source_ok = "ERROR"
    elif row["expected_source"] == "NONE":
        source_ok = answer == "NOT_FOUND"
    else:
        source_ok = (row["expected_source"], int(row["expected_page"])) in found

    results.append({"question": row["question"], "language": row["language"],
                    "expected_answer": row["expected_answer"], "answer": answer,
                    "source_ok": source_ok, "answer_ok": ""})
    print(number, source_ok, "|", answer[:100])
    time.sleep(10)

with open("tests/agent_results.csv", "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.DictWriter(f, fieldnames=results[0].keys())
    writer.writeheader()
    writer.writerows(results)