import random
import sys

QUESTIONS = {
    "Math": [
        {
            "question": "What is 7 x 8?",
            "choices": ["54", "56", "58", "60"],
            "answer": "56",
        },
        {
            "question": "What is 12 + 15?",
            "choices": ["25", "27", "28", "30"],
            "answer": "27",
        },
        {
            "question": "What is 9 - 4?",
            "choices": ["3", "4", "5", "6"],
            "answer": "5",
        },
        {
            "question": "What is 5 x 6?",
            "choices": ["30", "26", "32", "28"],
            "answer": "30",
        },
        {
            "question": "What is 15 ÷ 3?",
            "choices": ["4", "5", "6", "7"],
            "answer": "5",
        },
        {
            "question": "What is 11 + 9?",
            "choices": ["18", "19", "20", "21"],
            "answer": "20",
        },
        {
            "question": "What is 8 x 7?",
            "choices": ["56", "54", "64", "48"],
            "answer": "56",
        },
        {
            "question": "What is 14 - 6?",
            "choices": ["6", "7", "8", "9"],
            "answer": "8",
        },
        {
            "question": "What is 6 x 6?",
            "choices": ["30", "32", "34", "36"],
            "answer": "36",
        },
        {
            "question": "What is 20 ÷ 4?",
            "choices": ["4", "5", "6", "8"],
            "answer": "5",
        },
    ],
    "Science": [
        {
            "question": "What planet is known as the Red Planet?",
            "choices": ["Earth", "Mars", "Jupiter", "Venus"],
            "answer": "Mars",
        },
        {
            "question": "Which state of matter has a fixed volume but no fixed shape?",
            "choices": ["Solid", "Liquid", "Gas", "Plasma"],
            "answer": "Liquid",
        },
        {
            "question": "What gas do plants use to make food?",
            "choices": ["Oxygen", "Nitrogen", "Carbon dioxide", "Hydrogen"],
            "answer": "Carbon dioxide",
        },
        {
            "question": "Which part of the body pumps blood?",
            "choices": ["Liver", "Lungs", "Heart", "Skin"],
            "answer": "Heart",
        },
        {
            "question": "What tool do scientists use to look at very small objects?",
            "choices": ["Telescope", "Microscope", "Stethoscope", "Thermometer"],
            "answer": "Microscope",
        },
        {
            "question": "Which planet is closest to the Sun?",
            "choices": ["Mercury", "Venus", "Earth", "Mars"],
            "answer": "Mercury",
        },
        {
            "question": "What force keeps us on the ground?",
            "choices": ["Magnetism", "Gravity", "Friction", "Electricity"],
            "answer": "Gravity",
        },
        {
            "question": "What do bees collect from flowers?",
            "choices": ["Water", "Pollen", "Soil", "Leaves"],
            "answer": "Pollen",
        },
        {
            "question": "What is the hot, glowing gas around the Sun called?",
            "choices": ["Magma", "Plasma", "Steam", "Smoke"],
            "answer": "Plasma",
        },
        {
            "question": "Which body organ helps you breathe?",
            "choices": ["Heart", "Kidney", "Lungs", "Stomach"],
            "answer": "Lungs",
        },
    ],
    "Geography": [
        {
            "question": "Which continent is the Amazon rainforest in?",
            "choices": ["Africa", "Asia", "South America", "Europe"],
            "answer": "South America",
        },
        {
            "question": "What is the capital city of France?",
            "choices": ["Paris", "Rome", "Madrid", "Berlin"],
            "answer": "Paris",
        },
        {
            "question": "Which ocean is the largest?",
            "choices": ["Atlantic", "Indian", "Pacific", "Arctic"],
            "answer": "Pacific",
        },
        {
            "question": "Which country has the Great Pyramid of Giza?",
            "choices": ["Mexico", "Egypt", "China", "India"],
            "answer": "Egypt",
        },
        {
            "question": "What is the tallest mountain in the world?",
            "choices": ["K2", "Kangchenjunga", "Everest", "Lhotse"],
            "answer": "Everest",
        },
        {
            "question": "Which U.S. state is famous for Hollywood?",
            "choices": ["Texas", "Florida", "California", "New York"],
            "answer": "California",
        },
        {
            "question": "What river runs through Egypt?",
            "choices": ["Amazon", "Nile", "Mississippi", "Yangtze"],
            "answer": "Nile",
        },
        {
            "question": "Which country is also a continent?",
            "choices": ["Africa", "Europe", "Australia", "Asia"],
            "answer": "Australia",
        },
        {
            "question": "What is the largest desert in the world?",
            "choices": ["Sahara", "Gobi", "Kalahari", "Arctic"],
            "answer": "Sahara",
        },
        {
            "question": "Which city is known as the Big Apple?",
            "choices": ["Los Angeles", "Chicago", "New York", "Miami"],
            "answer": "New York",
        },
    ],
    "History": [
        {
            "question": "Who was the first president of the United States?",
            "choices": ["George Washington", "Abraham Lincoln", "Thomas Jefferson", "John Adams"],
            "answer": "George Washington",
        },
        {
            "question": "Which ancient wonder was built in Egypt?",
            "choices": ["Colosseum", "Great Wall", "Pyramids", "Stonehenge"],
            "answer": "Pyramids",
        },
        {
            "question": "What invention helped people communicate over long distances in the 1800s?",
            "choices": ["Telephone", "Internet", "Telegraph", "Radio"],
            "answer": "Telegraph",
        },
        {
            "question": "Which ship carried the Pilgrims to America in 1620?",
            "choices": ["Mayflower", "Santa Maria", "Titanic", "Beagle"],
            "answer": "Mayflower",
        },
        {
            "question": "Who wrote the Declaration of Independence?",
            "choices": ["John Adams", "Benjamin Franklin", "Thomas Jefferson", "James Madison"],
            "answer": "Thomas Jefferson",
        },
        {
            "question": "Which empire built roads across much of Europe?",
            "choices": ["Egyptian", "Roman", "Ottoman", "Mongol"],
            "answer": "Roman",
        },
        {
            "question": "Which year did the Wright brothers first fly a plane?",
            "choices": ["1900", "1903", "1910", "1914"],
            "answer": "1903",
        },
        {
            "question": "Who discovered America in 1492?",
            "choices": ["Christopher Columbus", "Vasco da Gama", "Ferdinand Magellan", "Marco Polo"],
            "answer": "Christopher Columbus",
        },
        {
            "question": "What wall once separated East and West Berlin?",
            "choices": ["Great Wall", "Berlin Wall", "Hadrian's Wall", "China Wall"],
            "answer": "Berlin Wall",
        },
        {
            "question": "What country did the United States gain independence from?",
            "choices": ["Spain", "France", "England", "Portugal"],
            "answer": "England",
        },
    ],
    "Entertainment": [
        {
            "question": "Which superhero is known as the Dark Knight?",
            "choices": ["Superman", "Spider-Man", "Batman", "Iron Man"],
            "answer": "Batman",
        },
        {
            "question": "Which animal is the main character in the movie 'Finding Nemo'?",
            "choices": ["Dolphin", "Shark", "Clownfish", "Octopus"],
            "answer": "Clownfish",
        },
        {
            "question": "Which instrument has black and white keys?",
            "choices": ["Guitar", "Drums", "Violin", "Piano"],
            "answer": "Piano",
        },
        {
            "question": "What do you call a story told through pictures in sequence?",
            "choices": ["Novel", "Poem", "Comic", "Essay"],
            "answer": "Comic",
        },
        {
            "question": "Which movie features a wizard school called Hogwarts?",
            "choices": ["Star Wars", "Harry Potter", "Lord of the Rings", "Narnia"],
            "answer": "Harry Potter",
        },
        {
            "question": "Which sport uses a bat and a ball and has nine innings?",
            "choices": ["Soccer", "Basketball", "Baseball", "Tennis"],
            "answer": "Baseball",
        },
        {
            "question": "Which musical group sang 'Yellow Submarine'?",
            "choices": ["The Beatles", "Queen", "ABBA", "The Rolling Stones"],
            "answer": "The Beatles",
        },
        {
            "question": "Which type of show features actors and multiple scenes?",
            "choices": ["Movie", "Play", "Magazine", "Document"],
            "answer": "Play",
        },
        {
            "question": "What color is the famous Oscar trophy?",
            "choices": ["Silver", "Gold", "Bronze", "Red"],
            "answer": "Gold",
        },
        {
            "question": "Which singing event is known as the 'Super Bowl of music'?",
            "choices": ["Grammy Awards", "Oscars", "Tony Awards", "Emmys"],
            "answer": "Grammy Awards",
        },
    ],
}

MAX_QUESTIONS = 10


def clear_screen():
    print("\n" * 2)


def prompt_choice(prompt, choices):
    while True:
        print(prompt)
        for index, option in enumerate(choices, start=1):
            print(f"  {index}. {option}")
        choice = input("Choose a number: ").strip()
        if choice.lower() in {"q", "quit", "exit"}:
            print("Goodbye!")
            sys.exit(0)
        if not choice.isdigit():
            print("Please enter a number.")
            continue
        index = int(choice)
        if 1 <= index <= len(choices):
            return choices[index - 1]
        print(f"Enter a number between 1 and {len(choices)}.")


def ask_question(question_data, number):
    print(f"\nQuestion {number}: {question_data['question']}")
    answer = prompt_choice("Select your answer:", question_data["choices"])
    correct = answer == question_data["answer"]
    if correct:
        print("Correct!\n")
    else:
        print(f"Wrong. The correct answer is: {question_data['answer']}\n")
    return correct


def display_missed_questions(missed):
    if not missed:
        return
    print("Review the questions you missed:")
    for question_data in missed:
        print(f"- {question_data['question']}")
        print(f"  Correct answer: {question_data['answer']}\n")


def run_quiz():
    clear_screen()
    print("Welcome to the Trivia Game!")
    print("Pick a category or type 'q' to quit.\n")

    category_choices = ["Mixed"] + list(QUESTIONS.keys())
    category = prompt_choice("Choose a category:", category_choices)

    if category == "Mixed":
        all_questions = []
        for question_list in QUESTIONS.values():
            all_questions.extend(question_list)
        questions = random.sample(all_questions, min(MAX_QUESTIONS, len(all_questions)))
    else:
        questions = random.sample(QUESTIONS[category], min(MAX_QUESTIONS, len(QUESTIONS[category])))

    score = 0
    missed = []
    for number, question_data in enumerate(questions, start=1):
        if ask_question(question_data, number):
            score += 1
        else:
            missed.append(question_data)

    print("Quiz complete!\n")
    print(f"Category: {category}")
    print(f"Score: {score} out of {len(questions)}")
    percentage = int(score * 100 / len(questions))
    print(f"Accuracy: {percentage}%")
    print()
    display_missed_questions(missed)
    print("Thanks for playing!")


def main():
    while True:
        run_quiz()
        choice = input("Play again? (y/n): ").strip().lower()
        if choice not in {"y", "yes"}:
            print("See you next time!")
            break


if __name__ == "__main__":
    main()
