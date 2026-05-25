# Name: Artem Brattsev
# Course: COP 2373
# Debugging Exercise


# This function calculates the discount amount.
def calculate_discount(price, discount_rate):

    # Multiply the price by the discount rate.
    discount_amount = price * discount_rate

    return discount_amount


# This function applies the discount to the original price.
def apply_discount(price, discount_amount):

    # Subtract the discount from the original price.
    new_price = price - discount_amount

    return new_price


# This function processes all products and displays prices.
def main():

    # Store product information in a list.
    products = [
        {"name": "Laptop", "price": 1000, "discount_rate": 0.1},
        {"name": "Smartphone", "price": 800, "discount_rate": 0.15},
        {"name": "Tablet", "price": "500", "discount_rate": 0.2},
        {"name": "Headphones", "price": 200, "discount_rate": 0.05}
    ]

    # Loop through each product.
    for product in products:

        # Get the product price.
        price = product["price"]

        # Get the discount rate.
        discount_rate = product["discount_rate"]

        # Check if the price is numeric.
        if not isinstance(price, (int, float)):

            # Display an error message.
            print(f"Error: Invalid price value for {product['name']}.")
            print("The price must be a number.")
            print()

            # Skip invalid data.
            continue

        # Calculate the discount amount.
        discount_amount = calculate_discount(price, discount_rate)

        # Calculate the final price.
        final_price = apply_discount(price, discount_amount)

        # Display product information.
        print(f"Product: {product['name']}")
        print(f"Original Price: ${price}")
        print(f"Discount Amount: ${discount_amount}")
        print(f"Final Price: ${final_price}")
        print()


# Start the program.
if __name__ == "__main__":
    main()
