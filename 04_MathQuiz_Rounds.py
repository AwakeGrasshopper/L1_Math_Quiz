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
                print(error)


def instructions():
    """Prints instructions"""

    print("""
*** Instructions ****

Attempt the math questions try your best to answer all of them correctly.

    """)

# Main routine
print("➕➕Math Quiz➕➕")
print()

want_instructions = yes_no("Do you want to see the instructions? ")

# checks if user enters yes (y) or no (n)
if want_instructions == "yes":
    instructions()


# ask user for number of rounds / infinite mode
rounds_wanted = int_check("How many rounds, <enter for infinite>", "")

if rounds_wanted == "infinite":
    mode = "infinite"
    rounds_wanted = 5

print()
print("➕Questions✖️")

score = 0
questions = 5
name = input("enter your name:")

while True:
       num1 = random.randint(10, 20)
       num2 = random.randint(10, 20)
       correct_answer = num1 + num2
       answer = int(input(f"What is {num1} + {num2}? "))
       if answer == correct_answer:
           print("Correct!")
           score += 1
       else:
        print(f"Wrong! The answer was {correct_answer}")
        print(f"\n{name}, you scored {score} out of {questions}!")







