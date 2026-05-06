'''
#built in function or constructor
empty_list = list()
print(len(empty_list))

empty_list = []
print(len(empty_list))

fruits=['Banana', 'orange', 'mango']
vegetables=['tomato','potato','cabbage','onion','carrot']
animal_products=['milk','meat','butter','yoghurt',]
web_techs=['HTML','CSS','JS','REACT','REDUX','NODE','MANGODB']
countries=['finland','estonia','denmark','sweden','norway']
print(fruits)
print(len(fruits))
print(vegetables)
print(len(vegetables))
,,,
def print_board(board):
    print("\n")
    print(board[0], "|", board[1], "|", board[2])
    print("--+---+--")
    print(board[3], "|", board[4], "|", board[5])
    print("--+---+--")
    print(board[6], "|", board[7], "|", board[8])
    print("\n")

def check_winner(board):
    winning_positions = [
        [0,1,2], [3,4,5], [6,7,8],
        [0,3,6], [1,4,7], [2,5,8],
        [0,4,8], [2,4,6]
    ]

    for pos in winning_positions:
        if board[pos[0]] == board[pos[1]] == board[pos[2]]:
            return True
    return False

def tic_tac_toe():
    board = [" "] * 9
    current_player = "X"

    for turn in range(9):
        print_board(board)

        try:
            move = int(input(f"Player {current_player}, enter position (1-9): ")) - 1
        except ValueError:
            print("Invalid input! Enter a number from 1 to 9.")
            continue

        if move < 0 or move > 8:
            print("Position out of range! Try again.")
            continue

        if board[move] != " ":
            print("Position already taken! Try again.")
            continue

        board[move] = current_player

        if check_winner(board):
            print_board(board)
            print(f"🎉 Player {current_player} wins!")
            return

        current_player = "O" if current_player == "X" else "X"

    print_board(board)
    print("It's a draw!")

# Run the game
tic_tac_toe()
