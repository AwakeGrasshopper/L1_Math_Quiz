import random

def yes_no(question):
    """Checks user response to a question is yes / no (y/n), returns 'yes' or 'no' """

    while True:

        response = input(question).lower()

        # check the user says yes / no / y /
        if response =="yes" or response == "y":
            return "yes"
        elif response == "no" or response == "n":
            return "no"
        else:
            print("please enter yes / no")


def int_check(question, exit_code= None):
    """checks users enter on integer more than / equal to 1 (or an exit code)."""

    error = "please enter an integer more than / equal to 1"

    while True:

        response = input(question)

        if response == exit_code:
            return response

        try:
                # checks response is an integer
                response = int(response)

                # checks response is more than zero
                if response <= 0:
                    print(error)
                else:
                    return response

        except ValueError:
                print("Please enter an integer above 0")


def instructions():
    """prints instructions"""

    print("""
*** Instructions ****

Attempt the math questions try your best to answer all of them correctly.

    """)


def string_checker(question, valid_ans=('yes', 'no')):
    """Checks users enter a valid response from a list"""

    error = f"please enter a valid option from the following list: {valid_ans}"

    while True:

        # get user response and make sure its lowercase
        user_response = input(question).lower()

        for item in valid_ans:
            # check if the user response is a word in the list
            if item == user_response:
                return item

            # check if the user response is the same as
            # the first letter of an item in the list
            elif user_response == item[0]:
                return  item

        # print error if use does not enter something that is valid
        print(error)
        print()

# main routine goes here

game_history = []


print("➕➕Math Quiz➕➕")
print()

# asks player if they want instructions
want_instructions = yes_no("Do you want to see the instructions? ")

# checks if user enters yes (y) or no (n)
if want_instructions == "yes":
    instructions()


# ask user for number of rounds / infinite mode
questions = int_check("How many rounds")

if questions == "":
    mode = "infinite"
    questions = 5

print()
print("➕Questions✖️")

score = 0
questions_answered = 0

next = "Next question"

# Enters your name and prints.
name = input("enter your name:")
print()

# randomise questions from 1 to 10 and stores feedback for end of the quiz

feedback = "questions: ", questions
feedback = "questions answered", questions_answered


print("questions", questions)
print("question_answered", questions_answered)
while questions > questions_answered:

    feedback = "questions", questions
    feedback = "questions answered", questions_answered

    num1 = random.randint(1, 10)
    num2 = random.randint(1, 10)
    correct_answer = num1 + num2
    answer = int(input(f"What is {num1} + {num2}? "))

    if answer == correct_answer:
        feedback = "Correct!"
        score += 1
    else:
        feedback = f"Wrong! The answer was {correct_answer}"

    questions_answered += 1
    print(f"\n{name}, you scored {score} out of {questions}!")


    


    # prints feedback at the end of the game
    round_feedback = (f"{next}, {feedback}")
    history_item = (f"round: {questions_answered} - {round_feedback}")

    print(round_feedback)
    game_history.append(history_item)

    # if users are in infinite mode, incase number of rounds
    if questions == "infinite":
        mode = "infinite"
        questions = 5

# ask user if they want to see their game history and output it if requested
see_history = string_checker("\n0o you want to see your game history?")
if see_history == "yes":
    for item in game_history:
        print(item)

print()
print("thanks for playing")


