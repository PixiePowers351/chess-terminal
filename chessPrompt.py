from colorama import Fore,Back,Style
import os

blackPos = [[0,x] for x in range(0,8)] + [[1,x] for x in range(0,8)]
blackPiece = ["♖","♘","♗","♕","♔","♗","♘","♖"] + ["♙" for x in range(0,8)]
whitePos = [[7,x] for x in range(0,8)] + [[6,x] for x in range(0,8)]
whitePiece = ["♜","♞","♝","♛","♚","♝","♞","♜"] + ["♟︎" for x in range(0,8)]

turn = 0

while True:
    os.system('cls')
    print("  a b c d e f g h")
    board = [[" " for x in range(0,8)] for y in range(0,8)]
    for x in range(0,16):
        board[blackPos[x][0]][blackPos[x][1]] = f"{Fore.BLACK}{Style.BRIGHT}{blackPiece[x]}"
    for x in range(0,16):
        board[whitePos[x][0]][whitePos[x][1]] = f"{Fore.WHITE}{Style.NORMAL}{whitePiece[x]}"

    for x in range(0,8):
        buffer = f"{8-x} "
        for y in range(0,8):
            if x % 2 == y % 2:
                buffer += f"{Back.BLUE}{board[x][y]} {Style.RESET_ALL}"
            else:
                buffer += f"{Back.BLACK}{Style.DIM}{board[x][y]} {Style.RESET_ALL}"
            
        print(buffer)
    if turn == 0:
        print("White's turn")
    else:
        print("Black's turn")

    movePosArray = None
    while movePosArray == None:
        movePosition = input("Enter piece position you want to move: ")
        for x in range(0,16):
            if (turn == 0 and whitePos[x] == [8-int(movePosition[1]),ord(movePosition[0])-97]) or (turn == 1 and blackPos[x] == [8-int(movePosition[1]),ord(movePosition[0])-97]):
                movePosArray = x
                break
        
        if movePosArray == None:
            print("Invalid position")
    
    move = input("Move to: ")
    
    if turn == 0:
        whitePos[movePosArray] = [8-int(move[1]),ord(move[0])-97]
        turn = 1
    else:
        blackPos[movePosArray] = [8-int(move[1]),ord(move[0])-97]
        turn = 0
