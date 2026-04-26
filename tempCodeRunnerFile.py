                player_score += 1
                result_text = f"{player_name} WINS 🎉"
            elif winner == "Computer":
                computer_score += 1
                result_text = "COMPUTER WINS 💻"
            else:
                result_text = "DRAW 🤝"

    pygame.display.update()

pygame.quit()