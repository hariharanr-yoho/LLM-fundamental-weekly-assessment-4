import csv
file_name = "results.csv"
with open(file_name, "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    rows = list(reader)
valid_tests = [
    "Summarisation",
    "Classification",
    "Information extraction",
    "Translation",
    "Code generation",
    "Knowledge cutoff",
    "Hallucination without safeguard",
    "Hallucination with safeguard",
    "Context length",
    "Arithmetic reasoning",
    "Logic puzzle"
]
unique_results = []
seen = set()
for row in rows:
    test = row["Test"].strip()
    if test in valid_tests and test not in seen:
        unique_results.append(row)
        seen.add(test)
with open(file_name, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["Test", "Prompt", "Result", "Rating"]
    )
    writer.writeheader()
    writer.writerows(unique_results)
print("Duplicate records removed successfully!")
print("Total unique experiments:", len(unique_results))
