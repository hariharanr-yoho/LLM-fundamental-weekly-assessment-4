import json
import random
from pathlib import Path
from simulation import simulated_story
def run_creative():
    random.seed(42)
    configurations = [
        {"temperature": 0, "top_p": 0.95},
        {"temperature": 0.7, "top_p": 0.95},
        {"temperature": 1.2, "top_p": 0.95},
        {"temperature": 0.7, "top_p": 0.3},
        {"temperature": 0.7, "top_p": 0.95}
    ]
    results = []
    for index, config in enumerate(configurations, 1):
        for run in range(1, 6):
            story = simulated_story()
            result = {
                "mode": "SIMULATED",
                "experiment": index,
                "run": run,
                "temperature": config["temperature"],
                "top_p": config["top_p"],
                "story": story
            }
            results.append(result)
            print(
                f"Experiment {index}, Run {run} "
                f"[SIMULATED]"
            )
    Path("results/creative_results.json").write_text(
        json.dumps(results, indent=4),
        encoding="utf-8"
    )
    return results
