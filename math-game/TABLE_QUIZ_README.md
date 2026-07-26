# Table Quiz README

This file explains how the `table_quiz.py` program works. It is written for a beginner who is learning Python.

## What the program does

- It asks you which multiplication table you want to practice.
- It asks 10 questions for that table.
- It checks if your answers are correct.
- It tells you your score at the end.

## How to run the program

1. Open a terminal in the `math-game` folder.
2. Run this command:

```bash
python table_quiz.py
```

3. Type a number from `1` to `10` when asked.
4. Answer each question like `5 x 1 = ?`.
5. At the end, it shows how many answers you got correct.

## Code explanation

Here is the code from `table_quiz.py`, with simple explanations for each part.

```python
# Interactive multiplication table quiz
print("Welcome to the table quiz!")
print("Choose a table from 1 to 10, then answer each question.")
```

- The `print(...)` lines show messages on the screen.
- They tell the player what the program does.

```python
while True:
    try:
        table = int(input("Which table do you want to practice? "))
        if 1 <= table <= 10:
            break
        print("Please choose a number from 1 to 10.")
    except ValueError:
        print("Please type a whole number.")
```

- `while True:` means "keep asking until the player gives a good answer." 
- `input(...)` waits for the player to type something.
- `int(...)` changes the typed text into a number.
- `if 1 <= table <= 10:` checks that the number is between 1 and 10.
- `break` stops the loop when the answer is good.
- `except ValueError:` catches wrong input, like letters or empty answers.

```python
print(f"Great! Let's practice the {table}-times table.")

score = 0
```

- This line shows which table the player chose.
- `score = 0` starts the score at zero.

```python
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
```

- `for i in range(1, 11):` means repeat the quiz questions from 1 to 10.
- Each time, it asks a multiplication question like `5 x 3 = ?`.
- It checks if the player's answer is the right number.
- If the answer is right, `score += 1` adds one point.
- If the answer is wrong, the program shows the correct answer.

```python
print(f"Nice work! You finished the quiz.")
print(f"You got {score} out of 10 correct.")
```

- These final lines show the quiz is finished.
- They also show the player's score.

## Words to know

- `print(...)`: show text on the screen.
- `input(...)`: wait for the player to type something.
- `int(...)`: turn typed text into a number.
- `while True`: repeat again and again until `break`.
- `for i in range(1, 11)`: do something for i = 1 to 10.
- `if`: check if something is true.
- `score += 1`: add one point to the score.

## What to try next

- Change the code so the quiz asks 12 questions instead of 10.
- Change the range from `1` to `10` to `1` to `12`.
- Change the score message to say "Great job!" when you get 10 out of 10.

If you want, I can also add a line-by-line comment version of the program inside the file itself.
