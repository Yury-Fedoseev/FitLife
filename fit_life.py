import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

print("\n" + "=" * 30)
print("Hello! I am the FitLife Bot! Let's get started.")
print("=" * 30, "\n")

user_name = input('What is you name? - ')
user_age = input('How old are you? - ')
user_weight = input('Enter your weight (kg), (for example: 57.4) - ')
user_height = input('Enter your height (m), (for example: 1.72) - ')

user_age_int = int(user_age)
user_weight_float = float(user_weight)
user_height_float = float(user_height)
user_name = user_name.title()

bmi = round((user_weight_float / (user_height_float ** 2)), 1)
water_per_kg = 30
water_ml_to_l = 1000
water_ml = user_weight_float * water_per_kg
water_l = round((water_ml / water_ml_to_l), 2)

print("\n" + "=" * 30)
print(f"Report for the user: {user_name}")
print(f"Your Body Mass Index (BMI): {bmi}")
print(f"Recommended daily water intake: {water_l} liters")
print("=" * 30)
print("\n", "The calculation is complete. Stay healthy!", sep="")
