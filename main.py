import game_data
import random
import art

def random_picker(number):
    """Generates a random number. Accepts a list."""
    random_number = random.choice(number)
    return random_number

def input_checker(message, wrong_input_message):
    """Displays the question for the input. Checks if the user's input is correct then returns a Boolean."""
    while True:
        user_input = input(f"{message}").strip().lower()
        if user_input in ['y', 'a']:
            return True
        elif user_input in ['n', 'b']:
            return False
        else:
            print(wrong_input_message)

not_game_over = True
while not_game_over:
    not_game_over = True
    play_game = input_checker("Do you want to play the game? Input 'y' for yes and 'n' for no: ", "Please input 'y' for yes and 'n' for no only.")

    if play_game:
        numbers = [i for i in range(0, len(game_data.data))]
        score = 0
        question_number1 = random_picker(numbers)
        numbers.remove(question_number1)
        while not_game_over:
            print(art.logo)
            question_number2 = random_picker(numbers)
            numbers.remove(question_number2)

            print(f"Personality A: {game_data.data[question_number1]["name"]}, {game_data.data[question_number1]["description"]} from {game_data.data[question_number1]["country"]}")
            print(f"Personality B: {game_data.data[question_number2]["name"]}, {game_data.data[question_number2]["description"]} from {game_data.data[question_number2]["country"]}")

            user_guess = input_checker("Who has more followers? ", "Please put 'a' or 'b' only.")

            if user_guess == True and game_data.data[question_number1]["follower_count"] > game_data.data[question_number2]["follower_count"] or user_guess == False and game_data.data[question_number1]["follower_count"] < game_data.data[question_number2]["follower_count"]:
                score += 1
                print(f"Correct! Your current score: {score}")
                if game_data.data[question_number1]["follower_count"] < game_data.data[question_number2]["follower_count"]:
                    print(f"You're correct! {game_data.data[question_number2]["name"]}({game_data.data[question_number2]["follower_count"]}) has more follower than {game_data.data[question_number1]["name"]}({game_data.data[question_number1]["follower_count"]})")
                    question_number1 = question_number2
                else:
                    print(f"You're correct! {game_data.data[question_number1]["name"]}({game_data.data[question_number1]["follower_count"]}) has more follower than {game_data.data[question_number2]["name"]}({game_data.data[question_number2]["follower_count"]})")
                    question_number2 = question_number1
            else:
                if game_data.data[question_number1]["follower_count"] < game_data.data[question_number2]["follower_count"]:
                    print(f"Sorry, that's wrong. {game_data.data[question_number2]["name"]}({game_data.data[question_number2]["follower_count"]}) has more follower than {game_data.data[question_number1]["name"]}({game_data.data[question_number1]["follower_count"]})")
                else:
                    print(f"Sorry, that's wrong. {game_data.data[question_number1]["name"]}({game_data.data[question_number1]["follower_count"]}) has more follower than {game_data.data[question_number2]["name"]}({game_data.data[question_number2]["follower_count"]})")
                print(f"Your final score: {score}")
                not_game_over = False

            if len(numbers) == 0:
                print(f"You got all answer! Congratulations! Your final score: {score}")
                not_game_over = False

    else:
        print("Game over!")
        not_game_over = False