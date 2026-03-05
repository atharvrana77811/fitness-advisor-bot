#we need to calculate bmi
gender = (input("ENTER GENDER MALE/FEMALE: ")).upper().strip()
height = int(input("ENTER YOUR HEIGHT IN CM: "))
weight = float(input("ENTER YOUR WEIGHT IN KG: "))
age  = int(input("ENTER YOUR AGE: "))
bmr= 655.1 + (9.563 * weight) + (1.850 * height)- (4.676 *age )
bmrf = 66.5 + (13.75 * weight ) + (5.003 * height ) - (6.75 * age)
def bmiclaculator():
    inmeters = height/100
    tosquare = inmeters**2
    toclaculate = round(weight/tosquare,2)
    if toclaculate <18.5:
        print(f"YOUR ARE UNDER WEIGHT AS YOUR BMI IS {toclaculate}\n ")
    elif (18.5<=toclaculate<=24.9):
        print(f"YOU HAVE NORMAL AS YOUR BMI IS {toclaculate}\n")
    elif(25<=toclaculate<=29.9):
        print(f"YOU ARE OVER WEIGHT AS YOUR BMI IS {toclaculate}\n")
    else:
        print(f"YOU ARE OBESE AS YOUR BMI IS {toclaculate}\n")
        
    return toclaculate
bmi = bmiclaculator()    

whatwant = input("BASED ON YOUR BMI YOUR GOAL IS BULK CUT OR MAINTAIN?\n").upper().strip()

# ---- UNDERWEIGHT ----
if bmi < 18.5:
    if whatwant == "BULK":
        print("\nWorkout: 3 days weight training, compound movements — squats, deadlifts, bench press"
              "\nDiet: High calorie, high protein — eat more than you burn"
              "\nRest: 4 days rest and recovery")
    elif whatwant == "CUT":
        print("\nYou are underweight. Cutting is not recommended. Focus on BULK instead.")
    elif whatwant == "MAINTAIN":
        print("\nYou are underweight. Maintaining may slow progress. Consider BULK.")
        

# ---- NORMAL ----
elif 18.5 <= bmi <= 24.9:
    if whatwant == "BULK":
        print("\nWorkout: 4 days weight training, progressive overload"
              "\nDiet: Slight calorie surplus, 1.6–2g protein per kg bodyweight"
              "\nRest: 3 days")
    elif whatwant == "CUT":
        print("\nWorkout: 4 days weights + 2 days cardio"
              "\nDiet: Calorie deficit, keep protein high"
              "\nRest: 1 day")
    elif whatwant == "MAINTAIN":
        print("\nWorkout: 3 days weight training + 2 days cardio"
              "\nDiet: Eat at maintenance calories, balanced macros"
              "\nRest: 2 days")

# ---- OVERWEIGHT ----
elif 25 <= bmi <= 29.9:
    if whatwant == "CUT":
        print("\nWorkout: 3 days cardio + 2 days light weights"
              "\nDiet: Calorie deficit, reduce carbs, high protein"
              "\nRest: 2 days")
    elif whatwant == "BULK":
        print("\nYou are overweight. Bulking is not recommended. Consider CUT.")
    elif whatwant == "MAINTAIN":
        print("\nMaintaining while overweight may not improve health. CUT is recommended.")

# ---- OBESE ----
else:
    if whatwant == "CUT":
        print("\nWorkout: Daily 30 min walking + 2 days light weights"
              "\nDiet: Significant calorie deficit, consult a doctor if needed"
              "\nRest: Active recovery days")
    else:
        print("\nAt this BMI level, CUT is strongly recommended for health.")
def tdee():

    if gender == "MALE":
        print(f"YOUR BMR IS {bmrf}")

    elif gender == "FEMALE":
        print(f"YOUR BMR IS {bmr}")


def activity():

    activity = input(
        "ENTER THE AMOUNT OF EXERCISE YOU DO:\n"
        "SEDENTARY, MODERATE, ACTIVE: "
    ).upper().strip()

    if gender == "MALE":

        if activity == "SEDENTARY":
            tdee = bmrf * 1.2
        elif activity == "MODERATE":
            tdee = bmrf * 1.55
        elif activity == "ACTIVE":
            tdee = bmrf * 1.725

    elif gender == "FEMALE":

        if activity == "SEDENTARY":
            tdee = bmr * 1.2
        elif activity == "MODERATE":
            tdee = bmr * 1.55
        elif activity == "ACTIVE":
            tdee = bmr * 1.725

    # after calculating tdee

    if whatwant == "BULK":
        tdee = tdee + 300
    elif whatwant == "CUT":
        tdee = tdee - 500

    elif whatwant == "MAINTAIN":
        tdee = tdee

    print("YOUR TARGET CALORIES ARE:", round(tdee))

activity()