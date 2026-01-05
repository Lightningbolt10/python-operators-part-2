weight = float(input("Enter your weight"))
height = float(input("Enter your height"))
bmi = weight/  (height**2)
print("Your bmi is",bmi)

if bmi<18.5:
    print("You are underweight")
elif bmi<24.9:
    print("You are absolutely normal")
else:
    print("Lose some weight cause you are fat")

