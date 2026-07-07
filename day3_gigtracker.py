print("Gig tracker — enter 'quit' at any prompt to exit")

gig = input("Enter the name of the gig: ").strip()
if gig.lower() == 'quit':
	print("Exit.")
	raise SystemExit

while True:
	estpay = input("Enter the estimated pay for the gig: ")
	if estpay.strip().lower() == 'quit':
		print("Exit.")
		raise SystemExit
	try:
		estpay_f = float(estpay)
		break
	except ValueError:
		print("Please enter a valid number for the estimated pay.")

while True:
	esthours = input("Enter the estimated hours for the gig: ")
	if esthours.strip().lower() == 'quit':
		print("Exit.")
		raise SystemExit
	try:
		esthours_f = float(esthours)
		if esthours_f <= 0:
			print("Estimated hours must be greater than zero.")
			continue
		break
	except ValueError:
		print("Please enter a valid number for the estimated hours.")

hourly_rate = estpay_f / esthours_f
print(f"The estimated pay for '{gig}' is ${estpay_f:.2f} for {esthours_f} hours of work.")
print(f"Estimated hourly rate: ${hourly_rate:.2f} per hour")