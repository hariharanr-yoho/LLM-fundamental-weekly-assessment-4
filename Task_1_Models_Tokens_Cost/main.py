from model_comparison import display_models
from token_counter import count_tokens
from cost_calculator import calculate_monthly_cost
def main():
    print("\n")
    print("WEEK 4 - TASK 1")
    print("LLM FUNDAMENTALS")
    print("")
    while True:
        print("\nChoose an option:")
        print("1. LLM Model Comparison")
        print("2. Token Counting")
        print("3. Cost Calculation")
        print("4. Run All Tasks")
        print("5. Exit")
        choice = input("\nEnter your choice: ")
        if choice == "1":
            display_models()
        elif choice == "2":
            count_tokens()
        elif choice == "3":
            calculate_monthly_cost()
        elif choice == "4":
            display_models()
            count_tokens()
            calculate_monthly_cost()
        elif choice == "5":
            print("Thank you!")
            break
        else:
            print("Invalid choice. Try again.")
if __name__ == "__main__":
    main()
