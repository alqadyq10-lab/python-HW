# Qusai_python.py
# Advanced Programming - Assignment #2
# Console Tic-Tac-Toe Game using OOP and Data Structures

class Player:
    def __init__(self, name, symbol):
        self.name = name
        self.symbol = symbol

    def show_info(self):
        print(self.name + " plays with symbol " + self.symbol)

    def choose_position(self):
        while True:
            try:
                position = int(input(self.name + " (" + self.symbol + "), choose position (1-9): "))
                if 1 <= position <= 9:
                    return position
                else:
                    print("Please choose a number from 1 to 9.")
            except ValueError:
                print("Invalid input. Please enter a number only.")


class Game:
    def __init__(self, player1, player2):
        self.board = [" " for _ in range(9)]
        self.position_map = {
            1: 0, 2: 1, 3: 2,
            4: 3, 5: 4, 6: 5,
            7: 6, 8: 7, 9: 8
        }
        self.players = [player1, player2]
        self.current_player = player1

    def display_board(self):
        print()
        print(" " + self.board[0] + " | " + self.board[1] + " | " + self.board[2])
        print("-----------")
        print(" " + self.board[3] + " | " + self.board[4] + " | " + self.board[5])
        print("-----------")
        print(" " + self.board[6] + " | " + self.board[7] + " | " + self.board[8])
        print()

    def make_move(self, position, player):
        index = self.position_map[position]

        if self.board[index] == " ":
            self.board[index] = player.symbol
            return True
        else:
            print("This position is already taken. Try another one.")
            return False

    def check_winner(self):
        winning_cases = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],   # rows
            [0, 3, 6], [1, 4, 7], [2, 5, 8],   # columns
            [0, 4, 8], [2, 4, 6]               # diagonals
        ]

        for case in winning_cases:
            first = case[0]
            second = case[1]
            third = case[2]

            if self.board[first] == self.board[second] == self.board[third] != " ":
                return True

        return False

    def is_draw(self):
        return " " not in self.board

    def switch_player(self):
        if self.current_player == self.players[0]:
            self.current_player = self.players[1]
        else:
            self.current_player = self.players[0]

    def reset_game(self):
        self.board = [" " for _ in range(9)]
        self.current_player = self.players[0]

    def play(self):
        self.reset_game()
        print("\nWelcome to Tic-Tac-Toe Game")
        print("Choose a number from 1 to 9 to place your symbol.")
        print("Positions are:")
        print(" 1 | 2 | 3")
        print("-----------")
        print(" 4 | 5 | 6")
        print("-----------")
        print(" 7 | 8 | 9")

        while True:
            self.display_board()
            position = self.current_player.choose_position()
            move_done = self.make_move(position, self.current_player)

            if move_done:
                if self.check_winner():
                    self.display_board()
                    print("Congratulations! " + self.current_player.name + " won the game.")
                    break

                if self.is_draw():
                    self.display_board()
                    print("The game ended in a draw.")
                    break

                self.switch_player()


def print_development_message():
    print("\nDevelopment note:")
    print("The main challenge was checking all winning cases and preventing players from choosing an occupied position.")
    print("I used basic Python concepts, OOP classes, lists, and a dictionary to organize the game logic.")


def main():
    print("Tic-Tac-Toe Game")

    player1_name = input("Enter Player 1 name: ")
    player2_name = input("Enter Player 2 name: ")

    player1 = Player(player1_name, "X")
    player2 = Player(player2_name, "O")

    player1.show_info()
    player2.show_info()

    game = Game(player1, player2)

    while True:
        game.play()

        replay = input("Do you want to play again? (yes/no): ").lower()

        if replay != "yes" and replay != "y":
            break

    print_development_message()
    print("Thank you for playing.")


main()
