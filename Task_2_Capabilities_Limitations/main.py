from lab_prompts import display_prompts
from evaluate import save_result, view_results
def main():
    while True:
        print("\n")
        print("       WEEK 4 - TASK 2")
        print("  CAPABILITIES AND LIMITATIONS LAB")
        print("")
        print("\n1. Display all experiment prompts")
        print("2. Record LLM results and ratings")
        print("3. View experiment results")
        print("4. Exit")
        choice = input("\nChoose an option: ")
        if choice == "1":
            display_prompts()
        elif choice == "2":
            save_result()
        elif choice == "3":
            view_results()
        elif choice == "4":
            print("Task 2 completed. Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")
if __name__ == "__main__":
    main()
