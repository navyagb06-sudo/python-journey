print("Enter the degree type (mca/bca):")
degree = input()

print("Enter the experience:")
experience = int(input())

print("Enter the skill test result:")
skills = int(input())

if (degree == "mca" or degree == "bca") and experience >= 2 and skills >= 70:
    print("Selected candidate")

elif (degree == "mca" or degree == "bca") and skills >= 50:
    print("Waitlisted")

else:
    print("Not selected")