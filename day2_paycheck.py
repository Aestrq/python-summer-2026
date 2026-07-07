print("Welcome to the paycheck calculator!")
hours_worked = float(input("How many hours did you work? "))
hourly_rate = float(input("What is your hourly rate? "))

if hours_worked > 40:
    regular_pay = 40 * hourly_rate
    overtime_pay = (hours_worked - 40) * hourly_rate * 1.5
    gross_pay = regular_pay + overtime_pay
else:
    gross_pay = hours_worked * hourly_rate

print("Your gross pay is $" , gross_pay)