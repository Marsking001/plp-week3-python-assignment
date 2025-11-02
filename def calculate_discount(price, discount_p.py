def calculate_discount(price, discount_percent):
    """Calculate the final price after applying a discount if it's 20% or higher."""
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:
        # No discount applied
        return price


# Prompt user for input
try:
    price = float(input("Enter the original price of the item: "))
    discount_percent = float(input("Enter the discount percentage: "))

    # Input validation
    if price < 0:
        print("Error: Price cannot be negative.")
    elif discount_percent < 0 or discount_percent > 100:
        print("Error: Discount percentage must be between 0 and 100.")
    else:
        final_price = calculate_discount(price, discount_percent)

        if final_price < price:
            print(f"Discount applied! Final price: ${final_price:.2f}")
        else:
            print(f"No discount applied. Final price: ${final_price:.2f}")

except ValueError:
    print("Please enter valid numeric values for price and discount percentage.")
