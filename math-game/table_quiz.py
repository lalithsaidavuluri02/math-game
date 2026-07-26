# Interactive multiplication table quiz
print("Welcome to the table quiz!")
print("Choose a table from 1 to 12, then answer each question.")

while True:
    try:
        table = int(input("Which table do you want to practice? "))
        if 1 <= table <= 10:
            break
        print("Please choose a number from 1 to 10.")
    except ValueError:
        print("Please type a whole number.")

print(f"Great! Let's practice the {table}-times table.")

score = 0
for i in range(1, 11):
    while True:
        try:
            answer = int(input(f"{table} x {i} = "))
            break
        except ValueError:
            print("Please type a whole number.")

    correct = table * i
    if answer == correct:
        score += 1
        print("Correct!\n")
    else:
        print(f"Not quite. The right answer is {correct}.\n")

print(f"Nice work! You finished the quiz.")
print(f"You got {score} out of 10 correct.")
