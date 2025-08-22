def calculate_due():
    try:
        total_bill = float(input("Enter the total bill amount: ₦"))
        amount_paid = float(input("Enter the amount paid by the customer: ₦"))

        if amount_paid < 0 or total_bill < 0:
            print("❌ Amounts cannot be negative. Please enter valid values.")
        elif amount_paid > total_bill:
            change = amount_paid - total_bill
            print(f"✅ Payment complete. Customer should receive ₦{change:.2f} as change.")
        elif amount_paid == total_bill:
            print("✅ Payment complete. No due amount.")
        else:
            due = total_bill - amount_paid
            print(f"💰 Customer still owes ₦{due:.2f}.")
    except ValueError:
        print("⚠️ Invalid input. Please enter numeric values only.")

calculate_due()
