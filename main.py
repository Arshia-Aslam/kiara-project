import pygame
import random

pygame.init()

# Ask player name
player_name = input("Enter your name: ")

# Screen
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Rock Paper Scissors")

# Colors
BG_COLOR = (30, 150, 200)
WHITE = (255, 255, 255)

# Font
font = pygame.font.SysFont(None, 50)

# Load images
rock_img = pygame.image.load("rock.png")
paper_img = pygame.image.load("paper.png")
scissors_img = pygame.image.load("scissors.png")

# Resize
rock_img = pygame.transform.scale(rock_img, (150, 150))
paper_img = pygame.transform.scale(paper_img, (150, 150))
scissors_img = pygame.transform.scale(scissors_img, (150, 150))

# Buttons
rock_rect = rock_img.get_rect(topleft=(50, 400))
paper_rect = paper_img.get_rect(topleft=(325, 400))
scissors_rect = scissors_img.get_rect(topleft=(600, 400))

# Scores
player_score = 0
computer_score = 0

choices = ["rock", "paper", "scissors"]

def get_winner(player, computer):
    if player == computer:
        return "Draw"
    elif (player == "rock" and computer == "scissors") or \
         (player == "paper" and computer == "rock") or \
         (player == "scissors" and computer == "paper"):
        return "Player"
    else:
        return "Computer"

running = True
player_choice = None
computer_choice = None
result_text = ""

while running:
    screen.fill(BG_COLOR)

    # Draw buttons
    screen.blit(rock_img, rock_rect)
    screen.blit(paper_img, paper_rect)
    screen.blit(scissors_img, scissors_rect)

    # Show player name + score
    score_text = font.render(f"{player_name}: {player_score}  |  Computer: {computer_score}", True, WHITE)
    screen.blit(score_text, (120, 40))

    # Show result
    result_surface = font.render(result_text, True, WHITE)
    screen.blit(result_surface, (250, 120))

    # Show choices
    if player_choice:
        if player_choice == "rock":
            screen.blit(rock_img, (100, 200))
        elif player_choice == "paper":
            screen.blit(paper_img, (100, 200))
        elif player_choice == "scissors":
            screen.blit(scissors_img, (100, 200))

    if computer_choice:
        if computer_choice == "rock":
            screen.blit(rock_img, (550, 200))
        elif computer_choice == "paper":
            screen.blit(paper_img, (550, 200))
        elif computer_choice == "scissors":
            screen.blit(scissors_img, (550, 200))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            if rock_rect.collidepoint(event.pos):
                player_choice = "rock"
            elif paper_rect.collidepoint(event.pos):
                player_choice = "paper"
            elif scissors_rect.collidepoint(event.pos):
                player_choice = "scissors"
            else:
                continue

            computer_choice = random.choice(choices)

            winner = get_winner(player_choice, computer_choice)

            if winner == "Player":
                player_score += 1
                result_text = f"{player_name} WINS 🎉"
            elif winner == "Computer":
                computer_score += 1
                result_text = "COMPUTER WINS 💻"
            else:
                result_text = "DRAW 🤝"

    pygame.display.update()

pygame.quit()