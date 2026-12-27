def estimate_cost(input_tokens, output_tokens, price_in, price_out):
    input_cost = (input_tokens / 1_000_000) * price_in
    output_cost = (output_tokens / 1_000_000) * price_out
    total_cost = input_cost + output_cost
    return {
        "input_cost": input_cost,
        "output_cost": output_cost,
        "total_cost": total_cost
    }
def calculate_monthly_cost():
    daily_chats = 1000
    input_per_chat = 1500
    output_per_chat = 400
    price_in = 0.75
    price_out = 4.50
    daily_input = daily_chats * input_per_chat
    daily_output = daily_chats * output_per_chat
    daily_result = estimate_cost(
        daily_input,
        daily_output,
        price_in,
        price_out
    )
    monthly_result = estimate_cost(
        daily_input * 30,
        daily_output * 30,
        price_in,
        price_out
    )
    print("\nCOST CALCULATION\n")
    print("Daily chats:", daily_chats)
    print("Input tokens per chat:", input_per_chat)
    print("Output tokens per chat:", output_per_chat)
    print("\nDaily input tokens:", daily_input)
    print("Daily output tokens:", daily_output)
    print("\nDaily input cost: $", daily_result["input_cost"])
    print("Daily output cost: $", daily_result["output_cost"])
    print("Daily total cost: $", daily_result["total_cost"])
    print("\nMonthly input cost: $", monthly_result["input_cost"])
    print("Monthly output cost: $", monthly_result["output_cost"])
    print("Monthly total cost: $", monthly_result["total_cost"])
if __name__ == "__main__":
    calculate_monthly_cost()
