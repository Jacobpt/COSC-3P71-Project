# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.

from Chess import Board
from Chess import RandomMoveMaker
from Chess import ChessGame
from Chess import UserPlayer


def print_hi(name):
    b = Board.Board()
    s = b.printBoard()

    # to play a game of chess:
    # make two objects of a type with the 'next_move' method to be your players
    # make a ChessGame object, and pass it the two players in the constructor
    # call the ChessGame objects 'run' method.
    # 'run'  will return 1 if white wins, -1 if black wins, 0 if it is a draw
    # UserPlayer has a console prompt, RandomMoveMaker makes moves at random
    # Ideally ALphaBetaEngine can perform a bit better than RandomMoveMaker

    #runs 10 games with random move makers
    for i in range(10):
        rmm = RandomMoveMaker.RandomMoveMaker(i)
        rmm2 = RandomMoveMaker.RandomMoveMaker(2*i)
        cg1 = ChessGame.ChessGame(rmm, rmm2)
        y = cg1.run()
        print(f"{y} after {cg1.moves} moves")


    #play against yourself
    up = UserPlayer.UserPlayer()
    up2 = UserPlayer.UserPlayer()
    cg = ChessGame.ChessGame(up, up2)
    x = cg.run()
    print(x)

    print(f'Hi, {name}')  # Press Ctrl+8 to toggle the breakpoint.


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    print_hi('PyCharm')

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
