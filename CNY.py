question1 = "Who was the first animal to win the race?"
options1 = ["A. Dragon", "B. Ox", "C. Rat", "D. Tiger"]
correct_answer1 = "C"

print(question1)
for options1 in options1:
    print(options1)

user_answer = input("Enter your choice (A, B, C, or D): ").upper()
if user_answer == correct_answer1:
    print("Correct!")
else:
    print(f"Wrong. The correct answer was {correct_answer1}.")


question2 = "Who was last to finish"
options2 = ["A. Dog", "B. Pig", "C. Goat", "D. Rooster"]
correct_answer2 = "B"

print(question2)
for options2 in options2:
    print(options2)

user_answer = input("Enter your choice (A, B, C, or D): ").upper()
if user_answer == correct_answer2:
    print("Correct!")
else:
    print(f"Wrong. The correct answer was {correct_answer2}.")
