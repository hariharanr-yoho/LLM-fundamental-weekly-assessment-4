from pathlib import Path
from classification import classify_tickets
from reasoning import run_reasoning
from creative import run_creative
from resume_extraction import run_resume_extraction
def main():
    Path("results").mkdir(exist_ok=True)
    print("\n" + "=" * 55)
    print("PROMPT ENGINEERING TOOLKIT")
    print("LOCAL SIMULATION MODE - NOT ACTUAL LLM RESULTS")
    print("=" * 55)
    print("\n1. CLASSIFICATION EXPERIMENT")
    classification = classify_tickets()
    print("\n2. REASONING EXPERIMENT")
    reasoning = run_reasoning()
    print("\n3. CREATIVE PROMPT EXPERIMENT")
    creative = run_creative()
    print("\n4. RESUME EXTRACTION EXPERIMENT")
    resume = run_resume_extraction()
    with open(
        "results/summary.txt",
        "w",
        encoding="utf-8"
    ) as file:
        file.write(
            "PROMPT ENGINEERING TOOLKIT\n"
            "MODE: LOCAL SIMULATION\n"
            "NOT ACTUAL OPENAI MODEL RESULTS\n\n"
        )
        file.write("CLASSIFICATION RESULTS\n")
        for version, result in classification.items():
            file.write(
                f"{version}: {result['correct']}/15 "
                f"({result['accuracy']}%) - SIMULATED\n"
            )
        file.write("\nREASONING RESULTS\n")
        for mode, result in reasoning.items():
            file.write(
                f"{mode}: {result['correct']}/5 "
                f"({result['accuracy']}%) - SIMULATED\n"
            )
        file.write("\nCREATIVE RESULTS\n")
        file.write(
            f"Total sample generations: {len(creative)}\n"
        )
        file.write("All creative outputs are SIMULATED.\n")
        file.write("\nRESUME EXTRACTION RESULTS\n")
        for mode, result in resume.items():
            file.write(
                f"{mode}: {result['invalid']}/5 invalid, "
                f"{result['correct']}/5 correct - SIMULATED\n"
            )
    print("\n" + "=" * 55)
    print("ALL EXPERIMENTS COMPLETED")
    print("MODE: LOCAL SIMULATION")
    print("Results saved in the results folder.")
    print("=" * 55)
if __name__ == "__main__":
    main()
