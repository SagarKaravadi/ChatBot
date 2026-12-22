
# Example token usage
input_tokens = 2000
output_tokens = 3000

# Hypothetical prices per million tokens
input_price = 0.50
output_price = 1.00

# Calculate input cost
input_cost = (
    input_tokens / 1_000_000
) * input_price

# Calculate output cost
output_cost = (
    output_tokens / 1_000_000
) * output_price

# Calculate total cost
total_cost = input_cost + output_cost

print("Input tokens:", input_tokens)
print("Output tokens:", output_tokens)

print("\nInput cost: $", input_cost)
print("Output cost: $", output_cost)

print("\nTotal cost: $", total_cost)
