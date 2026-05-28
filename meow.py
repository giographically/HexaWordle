
import turtle
import random
import sys  # to stop the program
from tkinter import messagebox

with open("answerlist.txt", "r") as f:
    # opens the answerlist file and turns it into a list
    word_list = f.read().splitlines()

try:
    with open("usedwords.txt", "r") as f:
        # if the usedwords file has text in it it will turn into a list
        used_words = f.read().splitlines()
except FileNotFoundError:  # if the file is empty the list is also empty
    used_words = []


wins = 0  # win tracker set to 0
points = 0  # point count set to 0
turtle.bgcolor("black")
turtle.hideturtle()  # hides the cursor arrow
turtle.penup()
turtle.goto(-145, 225)
turtle.pendown()
turtle.color("white")
# putting the game title at top of page
turtle.write("HEXAWORDLE", font=("Futura", 40, "normal"))
y = 200


# picks a random word NOT in used_words
def get_answer():
    available_words = []
    for w in word_list:
        if w not in used_words:
            available_words.append(w)
    return random.choice(available_words)


# calculates points depending on the amount of tries they use
def calculate_points(tries):
    if tries == 1:
        return 100
    elif tries == 2:
        return 80
    elif tries == 3:
        return 60
    elif tries == 4:
        return 40
    elif tries == 5:
        return 20
    else:
        return 0


def square(x, y, color, letter):  # takes in x and y coordinates and a color
    turtle.penup()
    turtle.goto(x, y)
    turtle.pendown()
    turtle.fillcolor(color)
    turtle.begin_fill()
    for _ in range(4):  # drawing the square
        turtle.forward(50)
        turtle.right(90)
    turtle.end_fill()  # ending the filling of the color
    turtle.penup()
    # setting the turtle to where the center of the square is
    turtle.goto(x + 15, y - 45)
    turtle.color("white")
    # writing the letter in the square
    turtle.write(letter, font=("Verdana", 40, "normal"))


def user_guess(prompt):  # prompting for the user's guess
    while True:
        my_input = turtle.textinput("6 letter word", prompt)
        if my_input is None:  # if the user presses cancel
            turtle.bye()  # exits the turtle screen
            sys.exit()  # stops the program
        my_input = my_input.lower()
        if not (my_input.isalpha() and len(my_input) == 6):
            messagebox.showinfo("Turtle Update",
                                "Input must be exactly 6 letters. Try again.")
        elif not check_if_word(my_input):  # if the word isn't in the wordlist
            messagebox.showinfo("Turtle Update", "Not in wordlist. Try again.")
        else:
            return my_input


def check_answer(my_input, answer, y):  # assigning correct colors
    x = -225
    colors = ["#787c7f"] * 6   # default all to gray
    remaining = []  # list of letters that aren't checked against yet
    for i in range(6):  # checking for right letter in right place
        if my_input[i] == answer[i]:
            colors[i] = "#6ca965"   # green
        else:
            remaining.append(answer[i])   # non-matched letters go in  list
    # checking if a letter should be yellow against the remaining letters
    for i in range(6):
        if colors[i] != "#6ca965":   # skip already-green letters
            if my_input[i] in remaining:
                colors[i] = "#c8b653"   # yellow
                remaining.remove(my_input[i])   # removes letter from the list
    for i, letter in enumerate(my_input):
        square(x, y, colors[i], letter)  # draws squares in the correct colors
        x += 75
    turtle.penup()
    turtle.goto(x, y - 25)


def play_round(answer):  # calling all the functions to make the gameplay
    global y
    global wins
    global points
    y = 200
    for i in range(6):  # where the program starts
        guess_prompt = "What is guess " + str(i + 1) + "?"
        my_input = user_guess(guess_prompt)
        check_answer(my_input, answer, y)   # checks the guess
        y -= 75  # moving to the next row
        if my_input == answer:
            wins += 1  # incrementing the win counter
            # calculates points won that round
            round_points = calculate_points(i + 1)
            points += round_points  # adds points to total point counter
            messagebox.showinfo("Results", f"You got it in {i + 1} tries!\n"
                                f"You earned {round_points} points. \n Total "
                                f"points: {points}")

            used_words.append(answer)  # adding answer to list of used words
            with open("usedwords.txt", "a") as f:
                f.write(answer + "\n")  # adding answer to file of used words

            response = messagebox.askyesno("Confirmation", "Congrats, "
                                           "you won! Would you like to play "
                                           "another round?")  # multiround
            if response:  # if the user selects yes
                turtle.clear()  # clearing the game for the next round
                turtle.penup()
                turtle.goto(-145, 225)
                turtle.pendown()
                turtle.color("white")
                # resetting the title
                turtle.write("HEXAWORDLE", font=("Futura", 40, "normal"))
                new_answer = get_answer()  # chooses a new word for the round
                play_round(new_answer)  # playing with the new word
            else:  # if they don't want to play another round
                # displaying win count and points
                messagebox.showinfo("Final Score", f"Wins: {wins}\nTotal "
                                    "Points: {points}\nThanks for playing!")
            return
    else:  # only runs if the for loop executes completely (used all guesses)
        # multiround feature
        response = messagebox.askyesno("Round Over", "You ran out of "
                                       f"guesses :( The answer was {answer}."
                                       f"\nYou got 0 points this round.\n"
                                       f"Total Points: {points}\nWould you"
                                       "like to play another round?")

        used_words.append(answer)  # adding answer to list of used words
        with open("usedwords.txt", "a") as f:
            f.write(answer + "\n")  # adding answer to file of used words

        if response:
            turtle.clear()  # clearing the game for the next round
            turtle.penup()
            turtle.goto(-145, 225)
            turtle.pendown()
            turtle.color("white")
            turtle.write("HEXAWORDLE", font=("Futura", 40,
                                             "normal"))  # resetting  title
            new_answer = get_answer()  # chooses a new word for the round
            play_round(new_answer)  # playing with the new word
        else:  # if they don't want to play another round
            # displaying win count and points
            messagebox.showinfo("Final Score",
                                f"Wins: {wins}\nTotal Points: {points}\n"
                                "Thank you for playing.")
        return


def check_if_word(x):
    # return true if the input is apart of the word list
    return x in word_list


if __name__ == '__main__':
    answer = get_answer()
    print(answer)
    play_round(answer)  # calling the playing function
