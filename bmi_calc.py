# equirements:
# •Build a BMI (Body Mass Index) calculator that computes the BMI score based on
# a person's weight and height.

weight=float(input("Enter your weight in kg:"))
height=float(input("Enter your height in meters:"))

BMI=weight/(height**2)

if BMI<18.5:
    print("Your BMI is : ", BMi," You are underwight")
elif BMI>=18.5 | BMI<=24.9:
    print("Your BMI is : ", BMI,"Your weight is normal.")
elif BMI>=25 | BMI<=29.9:
    print ("Your BMI is :",BMI,"You are overweight.")
else:
    print ("Your BMI is :",BMI,"You are obese.")
