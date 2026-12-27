import json
from pathlib import Path
from pydantic import ValidationError
from schemas.resume_schema import Resume
from simulation import load_json
def run_resume_extraction():
    resumes = load_json("data/resumes.json")
    results = {}
    for mode in ["plain", "json_mode"]:
        invalid = 0
        correct = 0
        outputs = []
        for index, item in enumerate(resumes):
            expected = item["expected"]
            if mode == "plain" and index < 2:
                raw = '{"name": "Incomplete JSON"'
            else:
                raw = json.dumps(expected)
            try:
                parsed = json.loads(raw)
                validated = Resume.model_validate(parsed)
                output = validated.model_dump()
                is_correct = output == expected
                if is_correct:
                    correct += 1
                outputs.append({
                    "id": item["id"],
                    "valid": True,
                    "correct": is_correct,
                    "data": output
                })
            except (json.JSONDecodeError, ValidationError) as error:
                invalid += 1
                outputs.append({
                    "id": item["id"],
                    "valid": False,
                    "error": str(error),
                    "raw_output": raw
                })
        results[mode] = {
            "mode": "SIMULATED",
            "total": len(resumes),
            "invalid": invalid,
            "valid": len(resumes) - invalid,
            "correct": correct,
            "accuracy": round(
                correct / len(resumes) * 100, 2
            ),
            "outputs": outputs
        }
        print(
            f"{mode}: {invalid}/5 invalid JSON outputs "
            f"[SIMULATED]"
        )
        print(
            f"Correct extractions: {correct}/5"
        )
    Path("results/resume_results.json").write_text(
        json.dumps(results, indent=4),
        encoding="utf-8"
    )
    return results
