"""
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

# Run the gamefrom colorama import Fore, Style, init

# Initialize colorama
init(autoreset=True)

def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32

def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9

while True:
    print(Fore.CYAN + "\n=== Temperature Converter ===")
    print(Fore.YELLOW + "1. Celsius to Fahrenheit")
    print(Fore.YELLOW + "2. Fahrenheit to Celsius")
    print(Fore.YELLOW + "3. Exit")

    choice = input(Fore.GREEN + "Enter your choice (1/2/3): ")

    if choice == '1':
        c = float(input(Fore.BLUE + "Enter temperature in Celsius: "))
        f = celsius_to_fahrenheit(c)
        print(Fore.MAGENTA + f"{c}°C = {f:.2f}°F")

    elif choice == '2':
        f = float(input(Fore.BLUE + "Enter temperature in Fahrenheit: "))
        c = fahrenheit_to_celsius(f)
        print(Fore.MAGENTA + f"{f}°F = {c:.2f}°C")

    elif choice == '3':
        print(Fore.RED + "Exiting program. Goodbye!")
        break

    else:
        print(Fore.RED + "Invalid choice! Please try again.")

    cont = input(Fore.GREEN + "\nDo you want to continue? (yes/no): ").lower()
    if cont != 'yes':
        print(Fore.RED + "Program terminated.")
        break
tic_tac_toe()
"""

# Initialize colorama
init(autoreset=True)

def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32

def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9

while True:
    print(Fore.CYAN + "\n=== Temperature Converter ===")
    print(Fore.YELLOW + "1. Celsius to Fahrenheit")
    print(Fore.YELLOW + "2. Fahrenheit to Celsius")
    print(Fore.YELLOW + "3. Exit")

    choice = input(Fore.GREEN + "Enter your choice (1/2/3): ")

    if choice == '1':
        c = float(input(Fore.BLUE + "Enter temperature in Celsius: "))
        f = celsius_to_fahrenheit(c)
        print(Fore.MAGENTA + f"{c}°C = {f:.2f}°F")

    elif choice == '2':
        f = float(input(Fore.BLUE + "Enter temperature in Fahrenheit: "))
        c = fahrenheit_to_celsius(f)
        print(Fore.MAGENTA + f"{f}°F = {c:.2f}°C")

    elif choice == '3':
        print(Fore.RED + "Exiting program. Goodbye!")
        break

    else:
        print(Fore.RED + "Invalid choice! Please try again.")

    cont = input(Fore.GREEN + "\nDo you want to continue? (yes/no): ").lower()
    if cont != 'yes':
        print(Fore.RED + "Program terminated.")
        break

    

