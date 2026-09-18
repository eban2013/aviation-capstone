import pgzrun
import pygame
import random

WIDTH = 1200
HEIGHT = 800
TITLE = "Plane Spotter Quiz"

questions = []
answers = []
correct_answer = ""
plane_image = None
question_number = 0
score = 0
game_state = "menu"
difficulty = ""

# Button Rectangles
easy_btn = Rect((425, 220), (350, 60))
medium_btn = Rect((425, 300), (350, 60))
hard_btn = Rect((425, 380), (350, 60))
instructions_btn = Rect((425, 460), (350, 60))
exit_btn = Rect((425, 540), (350, 60))

# Quiz buttons
answer_buttons = [
    Rect((150, 470), (420, 60)),
    Rect((630, 470), (420, 60)),
    Rect((150, 550), (420, 60)),
    Rect((630, 550), (420, 60))
]
next_btn = Rect((850, 700), (250, 55))
back_btn = Rect((50, 50), (150, 50))
play_again_btn = Rect((350, 620), (230, 60))
menu_btn = Rect((620, 620), (230, 60))


def draw_button(rect, text, color=(30, 80, 180)):
    screen.draw.filled_rect(rect, color)
    screen.draw.rect(rect, "white")
    screen.draw.text(text, center=rect.center, fontsize=28, color="white")


def get_question():
    global answers, correct_answer, plane_image

    parts = questions[question_number].split("|")
    answers = parts[1:5]
    correct_answer = answers[int(parts[5]) - 1]
    random.shuffle(answers)

    # The image is made the same size so every plane fits on the screen
    picture = pygame.image.load("aviation capstone/images/" + parts[0])
    plane_image = pygame.transform.scale(picture, (500, 300))


def read_question_file(anyfile):
    global questions, question_number, score, game_state

    file = open("aviation capstone/level/" + anyfile)
    content = file.read()
    questions = content.strip().split("\n")
    file.close()
    print(questions)

    random.shuffle(questions)
    questions = questions[:10]
    question_number = 0
    score = 0
    game_state = "quiz"
    get_question()


def draw_menu():
    screen.fill((135, 206, 235))
    screen.draw.text("PLANE SPOTTER QUIZ", center=(WIDTH // 2, 80),
                     fontsize=80, color="navy")
    screen.draw.text("Guess the Aircraft!", center=(WIDTH // 2, 145),
                     fontsize=45, color="black")

    draw_button(easy_btn, "Easy", (40, 150, 80))
    draw_button(medium_btn, "Medium")
    draw_button(hard_btn, "Hard", (190, 60, 60))
    draw_button(instructions_btn, "Instructions", (45, 65, 110))
    draw_button(exit_btn, "Exit", (100, 100, 100))


def draw_instructions():
    screen.fill((135, 206, 235))
    screen.draw.text("HOW TO PLAY", center=(WIDTH // 2, 100),
                     fontsize=65, color="navy")

    lines = [
        "1. Choose Easy, Medium, or Hard.",
        "2. Look at the picture of the plane.",
        "3. Click the name you think is correct.",
        "4. You will see if you were right or wrong.",
        "5. There are 10 questions in every quiz.",
        "6. Try to get the highest score you can!"
    ]

    for number in range(len(lines)):
        screen.draw.text(lines[number], center=(WIDTH // 2, 220 + number * 55),
                         fontsize=30, color="black")

    draw_button(back_btn, "Back", (45, 65, 110))


def draw_quiz():
    screen.fill((135, 206, 235))
    screen.draw.text(difficulty + " - Question " + str(question_number + 1) +
                     " of " + str(len(questions)), topleft=(40, 30),
                     fontsize=32, color="navy")
    screen.draw.text("Score: " + str(score), topright=(1160, 35),
                     fontsize=32, color="navy")
    screen.draw.text("What plane is this?", center=(WIDTH // 2, 100),
                     fontsize=38, color="black")

    screen.draw.filled_rect(Rect((350, 130), (500, 300)), "white")
    screen.blit(plane_image, (350, 130))

    for number in range(4):
        draw_button(answer_buttons[number], answers[number])


def draw_answer():
    draw_quiz()
    screen.draw.filled_rect(Rect((180, 640), (620, 55)), "white")
    draw_button(next_btn, "Next Question", (40, 150, 80))

    if game_state == "correct":
        screen.draw.text("Correct! Well done!", center=(490, 667),
                         fontsize=32, color="green")
    else:
        screen.draw.text("Wrong! It was " + correct_answer, center=(490, 667),
                         fontsize=28, color="red")


def draw_results():
    wrong = len(questions) - score
    screen.fill((135, 206, 235))
    screen.draw.text("QUIZ COMPLETE", center=(WIDTH // 2, 120),
                     fontsize=70, color="navy")
    screen.draw.text("You got " + str(score) + " out of " + str(len(questions)) + " right!",
                     center=(WIDTH // 2, 240), fontsize=45, color="black")

    if wrong <= 2:
        message = "Excellent work! You really know your planes!"
    elif wrong > len(questions) / 2:
        message = "Try again! You can do better next time."
    else:
        message = "Nice job! Keep practising your plane spotting."

    screen.draw.text(message, center=(WIDTH // 2, 340), fontsize=30, color="navy")
    draw_button(play_again_btn, "Play Again")
    draw_button(menu_btn, "Main Menu", (45, 65, 110))


def draw():
    if game_state == "menu":
        draw_menu()
    elif game_state == "instructions":
        draw_instructions()
    elif game_state == "quiz":
        draw_quiz()
    elif game_state == "correct" or game_state == "wrong":
        draw_answer()
    elif game_state == "results":
        draw_results()


def on_mouse_down(pos):
    global game_state, difficulty, score, question_number

    if game_state == "menu":
        if easy_btn.collidepoint(pos):
            difficulty = "Easy"
            read_question_file("easy.txt")

        elif medium_btn.collidepoint(pos):
            difficulty = "Medium"
            read_question_file("medium.txt")

        elif hard_btn.collidepoint(pos):
            difficulty = "Hard"
            read_question_file("hard.txt")

        elif instructions_btn.collidepoint(pos):
            game_state = "instructions"

        elif exit_btn.collidepoint(pos):
            exit()

    elif game_state == "instructions":
        if back_btn.collidepoint(pos):
            game_state = "menu"

    elif game_state == "quiz":
        for number in range(4):
            if answer_buttons[number].collidepoint(pos):
                if answers[number] == correct_answer:
                    score += 1
                    game_state = "correct"
                else:
                    game_state = "wrong"

    elif game_state == "correct" or game_state == "wrong":
        if next_btn.collidepoint(pos):
            question_number += 1
            if question_number == len(questions):
                game_state = "results"
            else:
                game_state = "quiz"
                get_question()

    elif game_state == "results":
        if play_again_btn.collidepoint(pos):
            read_question_file(difficulty.lower() + ".txt")
        elif menu_btn.collidepoint(pos):
            game_state = "menu"


pgzrun.go()
