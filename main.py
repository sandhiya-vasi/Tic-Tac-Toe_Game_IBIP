from game import create_board, display_board, check_winner, check_tie

def player_move(board, player):
    while True:
        try:
            move = int(input(f"Player {player}, enter your move (1-9): ")) - 1
            if 0 <= move < 9 and board[move] == " ":
                board[move] = player
                break
            else:
                print("Invalid move, try again!")
        except ValueError:
            print("Enter a number between 1 and 9.")

def play_game():
    scores = {"X": 0, "O": 0, "Tie": 0}  # scoreboard

    while True:
        board = create_board()
        current_player = "X"
        while True:
            display_board(board)
            player_move(board, current_player)
            if check_winner(board, current_player):
                display_board(board)
                print(f"🎉 Player {current_player} wins!")
                scores[current_player] += 1
                break
            if check_tie(board):
                display_board(board)
                print("🤝 It's a tie!")
                scores["Tie"] += 1
                break
            current_player = "O" if current_player == "X" else "X"

        # Show scoreboard
        print("\n📊 Scoreboard:")
        print(f"Player X: {scores['X']} | Player O: {scores['O']} | Ties: {scores['Tie']}")

        replay = input("Do you want to play again? (y/n): ").lower()
        if replay != "y":
            print("Thanks for playing Tic Tac Toe!")
            break

if __name__ == "__main__":
    play_game()