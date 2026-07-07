print("Welcome to the tip calculator! (type 'quit' at any prompt to exit)")

while True:
	bill = input("Enter the bill amount: ")
	if bill.strip().lower() == 'quit':
		print("Goodbye!")
		break
	try:
		bill_f = float(bill)
		if bill_f < 0:
			print("Bill amount must be non-negative.")
			continue
	except ValueError:
		print("Please enter a valid number for the bill or 'quit'.")
		continue

	tip_percentage = input("Enter the tip percentage (e.g., 15 for 15%): ")
	if tip_percentage.strip().lower() == 'quit':
		print("Goodbye!")
		break
	try:
		tip_f = float(tip_percentage)
	except ValueError:
		print("Please enter a valid number for the tip percentage or 'quit'.")
		continue

	split = input("Enter the number of people to split the bill: ")
	if split.strip().lower() == 'quit':
		print("Goodbye!")
		break
	try:
		split_n = int(split)
		if split_n <= 0:
			print("Number of people must be at least 1.")
			continue
	except ValueError:
		print("Please enter a valid integer for the number of people or 'quit'.")
		continue

	total = bill_f + (bill_f * tip_f / 100)
	per_person = total / split_n
	print(f"The total bill amount is ${total:.2f}")
	if split_n > 1:
		print(f"Each person should pay: ${per_person:.2f}")
	print()