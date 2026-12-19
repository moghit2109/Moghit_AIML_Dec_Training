# Question 3: Online Shopping Discount Eligibility

order_amount = float(input("Enter the order amount in rupees: "))
membership = input('Are you a member? Enter "yes" or "no": ').strip().lower()

# Validate the order amount and membership response.
if order_amount < 0 or order_amount > 100000:
    print("Invalid order amount. Enter an amount from ₹0 to ₹1,00,000.")
elif membership != "yes" and membership != "no":
    print('Invalid membership status. Please enter "yes" or "no".')
else:
    discount_percentage = 0

    if order_amount >= 5000:
        discount_percentage = 15
    elif membership == "yes" and order_amount >= 2000 and order_amount < 5000:
        discount_percentage = 10

    discount_amount = order_amount * discount_percentage / 100
    final_amount = order_amount - discount_amount

    print("\nOrder Summary")
    print("Original amount: ₹", format(order_amount, ".2f"))
    print("Discount percentage:", str(discount_percentage) + "%")
    print("Discount amount: ₹", format(discount_amount, ".2f"))
    print("Final payable amount: ₹", format(final_amount, ".2f"))

    if discount_percentage > 0:
        print("Eligibility status: Eligible for discount")
    else:
        print("Eligibility status: Not eligible for discount")
