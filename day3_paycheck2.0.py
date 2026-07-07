print("Welcome to the paycheck calculator! (type 'quit' to exit)")

while True:
    hrs = input("How many hours did you work? ")
    if hrs.strip().lower() == 'quit':
        print("Goodbye!")
        break
    try:
        hours_worked = float(hrs)
    except ValueError:
        print("Please enter a number for hours worked or 'quit'.")
        continue

    rate_in = input("What is your hourly rate? ")
    if rate_in.strip().lower() == 'quit':
        print("Goodbye!")
        break
    try:
        hourly_rate = float(rate_in)
    except ValueError:
        print("Please enter a number for the hourly rate or 'quit'.")
        continue

    if hours_worked > 40:
        regular_pay = 40 * hourly_rate
        overtime_pay = (hours_worked - 40) * hourly_rate * 1.5
        gross_pay = regular_pay + overtime_pay
    else:
        gross_pay = hours_worked * hourly_rate

    print(f"Your gross pay is ${gross_pay:.2f}\n")