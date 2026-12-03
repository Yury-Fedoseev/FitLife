import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

print("\n" + "=" * 30)
print("Hello! I am the FitLife Bot! Let's get started.")
print("=" * 30, "\n")

# Запрос имени
user_name = input('What is you name? - ')
user_name = user_name.title()

# Запрос возраста
while True:
    try:
        user_age = input("How old are you? - ")
        user_age = int(user_age)
        break
    except ValueError:
        print("Invalid input. Please try again. For example - 28")

print(f"You have indicated your age - {user_age}")

# Запрос веса
while True:
    try:
        user_weight = input("Enter your weight (kg) - ")
        user_weight_float = float(user_weight)
        break
    except ValueError:
        print("Invalid input. Please try again. For example - 52.5")

print(f"You have indicated your weight - {user_weight_float}")

# Запрос роста
while True:
    try:
        user_height = input("Enter your height (m) - ")
        user_height_float = float(user_height)
        break
    except ValueError:
        print("Invalid input. Please try again. For example - 1.72")

print(f"You have indicated your height - {user_height_float} m")

WATER_PER_KG = 30   # норма потребления воды - 30 мл на 1 кг текущего веса
WATER_ML_TO_L = 1000   # в 1 литре 1000 миллилитров

bmi = round((user_weight_float / (user_height_float ** 2)), 1)
water_ml = user_weight_float * WATER_PER_KG
water_l = round((water_ml / WATER_ML_TO_L), 2)

print("\n" + "=" * 30)
print(f"Report for the user: {user_name}")
print(f"Your Body Mass Index (BMI): {bmi}")
print(f"Recommended daily water intake: {water_l} liters")
print("=" * 30)
print("\n", "The calculation is complete. Stay healthy!", sep="")
