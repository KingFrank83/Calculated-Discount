def calculate_discount(price, discount_percent):
    """
    Calculate the final price after applying discount.
    Discount is applied only if discount_percent >= 20.
    """
    if discount_percent >= 20:
        final_price = price - (price * discount_percent / 100)
        return final_price
    else:
        return price

price = float(input("Enter the original price of the item: "))
discount_percent = float(input("Enter the discount percentage: "))

final_price = calculate_discount(price, discount_percent)

if discount_percent >= 20:
    print(f"The final price after {discount_percent}% discount is: {final_price:.2f}")
else:
    print(f"No discount applied. The price remains: {final_price:.2f}")


print("\n--- Test Cases ---")
test_cases = [
    (100, 10),
    (200, 20),
    (150, 50),
    (80, 0),
    (1000, 30),
]

print(f"{'Price':<10}{'Discount %':<12}{'Final Price':<12}")
print("-" * 34)

for price, discount in test_cases:
    result = calculate_discount(price, discount)
    print(f"{price:<10}{discount:<12}{result:<12.2f}")