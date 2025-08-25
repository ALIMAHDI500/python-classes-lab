class Game:

    def __init__(
        self,
        board={
            "a1": None,
            "b1": None,
            "c1": None,
            "a2": None,
            "b2": None,
            "c2": None,
            "a3": None,
            "b3": None,
            "c3": None,
        },
        tie=False,
        winner=None,
        turn="X",
    ):
        self.turn = turn
        self.tie = tie
        self.winner = winner
        self.board = board

    def play_game(self):

        print("Welcom to tick tak game")

        render(self)
        get_move(self)
        check_for_winner(self)
        check_for_tie(self)
        switch_turn(self)
        print_message(self)


def render(self):

    print_board(self)


def print_board(self):
    b = self.board
    print(
        f"""
        A   B   C
    1)  {b['a1'] or ' '} | {b['b1'] or ' '} | {b['c1'] or ' '}
        ----------
    2)  {b['a2'] or ' '} | {b['b2'] or ' '} | {b['c2'] or ' '}
        ----------
    3)  {b['a3'] or ' '} | {b['b3'] or ' '} | {b['c3'] or ' '}
  """
    )


def print_message(self):
    print("Tic-tac-toe game ")

    if self.tie == True:
        print("Tie game!")

    elif self.winner != None:
        print(f"{self.winner} wins the game!")

    elif self.winner == None or self.tie == False:
        print(f"It's player {self.turn}'s turn!")


def get_move(self):

    while self.winner != None or self.tie == False:
        move = input(f"Enter a valid movie (example: A1): ").lower()
        if move not in "a1 a2 a3" and move not in "b1 b2 b3" and move not in "c1 c2 c3":
            print("Invalid Input please enter A,B,C 1,2,3")
        elif self.board[move] != None:
            print(f"Invalid Input {move} already taken!")
            continue

        self.board[move] = self.turn
        switch_turn(self)
        check_for_tie(self)
        print_board(self)

        if check_for_winner(self):
            break


def check_for_winner(self):
    if (
        self.board["a1"] != None
        and self.board["a1"]
        and (self.board["a1"] == self.board["b1"] == self.board["c1"])
    ):
        self.winner = self.board["b1"]
        return True
    if (
        self.board["a2"] != None
        and self.board["a2"]
        and (self.board["a2"] == self.board["b2"] == self.board["c2"])
    ):
        self.winner = self.board["a2"]
        return True
    if (
        self.board["a3"] != None
        and self.board["a3"]
        and (self.board["a3"] == self.board["b3"] == self.board["c3"])
    ):
        self.winner = self.board["a3"]
        return True
    if (
        self.board["a1"] != None
        and self.board["a1"]
        and (self.board["a1"] == self.board["a2"] == self.board["a3"])
    ):
        self.winner = self.board["a1"]
        return True
    if (
        self.board["b1"] != None
        and self.board["b1"]
        and (self.board["b1"] == self.board["b2"] == self.board["b3"])
    ):
        self.winner = self.board["b1"]
        return True
    if (
        self.board["c1"] != None
        and self.board["c1"]
        and (self.board["c1"] == self.board["c2"] == self.board["c3"])
    ):
        self.winner = self.board["c1"]
        return True
    if (
        self.board["a1"] != None
        and self.board["a1"]
        and (self.board["a1"] == self.board["b2"] == self.board["c3"])
    ):
        self.winner = self.board["a1"]
        return True
    if (
        self.board["a3"] != None
        and self.board["a3"]
        and (self.board["a3"] == self.board["b2"] == self.board["c1"])
    ):
        self.winner = self.board["a3"]
        return True

    return False


def check_for_tie(self):

    for x in self.board.values():
        if x == None:
            return False

    self.tie = True

    if self.winner == None and self.tie == True:
        return True


def switch_turn(self):
    if self.turn == "X" and self.winner == None:
        self.turn = "O"
        print(f"It's player {self.turn}'s turn!")
    elif self.turn == "O" and self.winner == None:
        self.turn = "X"
        print(f"It's player {self.turn}'s turn!")
    else:
        pass


game_instance = Game()
game_instance.play_game()
