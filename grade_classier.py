# xercise2： Grade Classifier
# Objective: Create a program that takes students' scores as input and assigns a grade
# based on the score. The grades should be A, B, C, D, or F.
# Requirements:
# • Ask for user input(format: [score1,score2,score3,…])
input_scores=input("Enter the scores separated by commas: ")
scores=[input_scores.split(",")]
results=[]
# • Utilize a list to store scores and their corresponding grades.
# • Iterate over the list of scores using a loop.
for score in scores[0]:
    score=float(score)
    if score>=90:
        grade="A"
    elif score>=80:
        grade ="B"
    elif score>=70:
        grade="C"
    elif score>=60:
        grade="D"
    else:
        grade="F"

    results.append((score, grade))
    print(f"Score:{score:.1f},Grade:{grade}")

# • Use comparison operators within conditional statements to determine the
# appropriate grade for each score.
# • Print each student's score (keep 1 place after point) along with their respective grade.
# A: 90 and above
# B: 80 to 89
# C: 70 to 79
# D: 60 to 69
# F: below 60