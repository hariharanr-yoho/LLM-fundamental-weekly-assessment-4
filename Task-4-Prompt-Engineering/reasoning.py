import json
from pathlib import Path
from simulation import load_json, simulated_reasoning
def run_reasoning():
    problems = load_json("data/word_problems.json")
    results = {}
    conditions = ["plain", "step_instruction"]
    for condition in conditions:
        outputs = simulated_reasoning(
            problems, condition
        )
        correct = sum(
            1 for item in outputs if item["correct"]
        )
        total = len(problems)
        results[condition] = {
            "mode": "SIMULATED",
            "correct": correct,
            "total": total,
            "accuracy": round(correct / total * 100, 2),
            "outputs": outputs
        }
        print(
            f"{condition}: {correct}/{total} "
            f"[SIMULATED]"
        )
    Path("results/reasoning_results.json").write_text(
        json.dumps(results, indent=4),
        encoding="utf-8"
    )
    return results
