def calculate_bmi(weight, height):
    bmi = weight / (height ** 2)
    return round(bmi, 2)


def bmi_category(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal Weight"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obese"


def get_valid_input(prompt, min_val, max_val):
    while True:
        try:
            value = float(input(prompt))

            if value < min_val or value > max_val:
                print(f"⚠ Please enter a value between {min_val} and {max_val}")
                continue

            return value

        except ValueError:
            print("⚠ Invalid input. Please enter a number.")


def main():
    print("===== BMI Calculator =====")

    weight = get_valid_input("Enter weight (kg): ", 1, 300)
    height = get_valid_input("Enter height (meters): ", 0.5, 2.5)

    bmi = calculate_bmi(weight, height)
    category = bmi_category(bmi)

    print("\n✅ Result")
    print(f"BMI: {bmi}")
    print(f"Category: {category}")


if __name__ == "__main__":
    main()
