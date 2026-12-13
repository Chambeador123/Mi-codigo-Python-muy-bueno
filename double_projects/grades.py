grade = int(input("Enter the students grade, we calculate:"))

if grade <= 20:
    print("Needs summer school and tutoring. Failed.")
elif grade <= 50:
    print("Could use some help at home. Failed.") 
elif grade <= 70:
    print("Passed. Can do better, though.")
elif grade >= 70:
    print("Excellent work! You have passed.")
else:
    print("Must have gotten extra points... or just an invalid number!")
