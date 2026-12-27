import csv
import os
CSV_FILE = "results.csv"
HEADERS = ["Test", "Prompt", "Result", "Rating"]
def save_result():
    test_name = input("\nEnter test name: ")
    prompt = input("Enter prompt used: ")
    print("\nPaste the LLM result below.")
    print("Type END on a separate line when finished.")
    result_lines = []
    while True:
        line = input()
        if line.strip() == "END":
            break
        result_lines.append(line)
    result = "\n".join(result_lines)
    while True:
        try:
            rating = int(input("Enter rating (1-5): "))
            if 1 <= rating <= 5:
                break
            print("Enter a number between 1 and 5.")
        except ValueError:
            print("Please enter a valid number.")
    file_exists = os.path.exists(CSV_FILE)
    with open(CSV_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        if not file_exists or os.path.getsize(CSV_FILE) == 0:
            writer.writerow(HEADERS)
        writer.writerow([
            test_name,
            prompt,
            result,
            rating
        ])
    print("\nResult saved successfully!")
def view_results():
    if not os.path.exists(CSV_FILE):
        print("Results file not found.")
        return
    with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        if reader.fieldnames != HEADERS:
            print("CSV headers are incorrect. Please check results.csv.")
            return
        rows = list(reader)
        if not rows:
            print("No experiment results saved yet.")
            return
        print("\nSAVED EXPERIMENT RESULTS")
        for row in rows:
            print("\nTest:", row["Test"])
            print("Prompt:", row["Prompt"])
            print("Result:", row["Result"])
            print("Rating:", row["Rating"])
            print("-" * 50)
if __name__ == "__main__":
    while True:
        print("\n1. Record LLM result")
        print("2. View saved results")
        print("3. Exit")
        choice = input("Choose an option: ")
        if choice == "1":
            save_result()
        elif choice == "2":
            view_results()
        elif choice == "3":
            break
        else:
            print("Invalid choice.")
