
def bmi():
    while True:
        print("Welcome to the BMI Calculator!")
        print("Please enter your weight in pounds and height in feet to calculate your Body Mass Index (BMI).")
        
        # Get weight with retry on invalid input
        while True:
            weight_input = input("Enter your weight in pounds: ")
            if weight_input.lower() == "quit":
                print("Exiting the BMI Calculator. Goodbye!")
                return
            try:
                weight = float(weight_input)
                break
            except ValueError:
                print("Invalid input. Please enter a number for weight.")
        
        # Get height with retry on invalid input
        while True:
            height_input = input("Enter your height in feet: ")
            if height_input.lower() == "quit":
                print("Exiting the BMI Calculator. Goodbye!")
                return
            try:
                height = float(height_input)
                break
            except ValueError:
                print("Invalid input. Please enter a number for height.")
        
        height_in_inches = height * 12
        bmi_value = (weight / (height_in_inches ** 2)) * 703
        print(f"Your BMI is: {bmi_value:.2f}")

bmi()