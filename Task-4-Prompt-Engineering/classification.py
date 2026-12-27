import json
from pathlib import Path
from simulation import load_json, simulated_classification
def classify_tickets():
    tickets = load_json("data/golden_tickets.json")
    results = {}
    for version in ["v1", "v2", "v3"]:
        predictions = simulated_classification(
            tickets, version
        )
        correct = sum(
            1 for item in predictions if item["correct"]
        )
        total = len(tickets)
        accuracy = correct / total * 100
        results[version] = {
            "mode": "SIMULATED",
            "correct": correct,
            "total": total,
            "accuracy": round(accuracy, 2),
            "predictions": predictions
        }
        print(
            f"{version}: {correct}/{total} "
            f"({accuracy:.2f}%) [SIMULATED]"
        )
    Path("results/classification_results.json").write_text(
        json.dumps(results, indent=4),
        encoding="utf-8"
    )
    return results
