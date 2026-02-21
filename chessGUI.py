from colorama import Fore,Back, Style
import keyboard
import os
import time
import copy

board = []
#dictionary that stores position of all pieces
pos = [{'rL':[0,0],'nL':[0,1],'bL':[0,2],'q':[0,3],'k':[0,4],'bR':[0,5],'nR':[0,6],'rR':[0,7],'p0':[1,0], 'p1':[1,1], 'p2':[1,2], 'p3':[1,3], 'p4':[1,4], 'p5':[1,5], 'p6':[1,6], 'p7':[1,7]},
       {'rL':[7,0],'nL':[7,1],'bL':[7,2],'q':[7,3],'k':[7,4],'bR':[7,5],'nR':[7,6],'rR':[7,7],'p0':[6,0], 'p1':[6,1], 'p2':[6,2], 'p3':[6,3], 'p4':[6,4], 'p5':[6,5], 'p6':[6,6], 'p7':[6,7]}]

#dictionary that stores order of pieces in dictionary
pieceOrder = [['rL','nL','bL','q','k','bR','nR','rR'] + [f'p{x}' for x in range(8)]for x in range(2)]

#dictionary with all piece character
pieceChar = ({'r':'♜', 'n':'♞','b':'♝','q':f'{Style.BRIGHT}♛','k':'♚','p':'♟︎'},
             {'r':'♖', 'n':'♘','b':'♗','q':'♕','k':'♔','p':'♙'})

#selected piece [0: black/white, 1: piece code, 2: select]
select = [1,0,0]

valid = []

def display(tSleep):
    os.system('cls')

    #initialise board
    global board
    board = [['' for x in range(8)] for y in range(8)]

    #add pieces into board
    for x in range(2):
        for y in pieceOrder[x]:
            board[pos[x][y][0]][pos[x][y][1]] = f'{x}' + y

    #display board
    for x in range(0,8):
        buffer = ''
        for y in range(0,8):
            #full cell
            if len(board[x][y]) > 0:
                char = f"{pieceChar[int(board[x][y][0])][board[x][y][1]]}"

                #select
                if pos[select[0]][pieceOrder[select[0]][select[1]]] == [x,y]:
                    buffer += f'{Back.LIGHTCYAN_EX if (x%2 == y%2) and select[2] == 1 else Back.CYAN if select[2] == 1 else Back.RED if select[2] == 2 else Back.BLUE}' + f'{Fore.BLACK if board[x][y][0] == "0" else ""}' + f'{""}' + f"{char} " + f"{Style.RESET_ALL}"
                
                #valid
                elif [x,y] in valid:
                    if board[x][y][0] != str(select[0]):
                        buffer += f'{Back.LIGHTYELLOW_EX if (x%2 == y%2) else Back.YELLOW}' + f'{Fore.BLACK if board[x][y][0] == "0" else ""}' + f'{Style.DIM if board[x][y][0] == "0" else ""}' + f"{char} " + f"{Style.RESET_ALL}"
                    else:
                        buffer += f'{Back.LIGHTGREEN_EX if (x%2 == y%2) else Back.GREEN}' + f'{Fore.BLACK if board[x][y][0] == "0" else ""}' + f'{Style.DIM if board[x][y][0] == "0" else ""}' + f"{char} " + f"{Style.RESET_ALL}"
                
                #others
                else:
                    buffer += f'{Back.LIGHTBLACK_EX if (x%2 == y%2) else Back.WHITE}' + f'{Fore.BLACK if board[x][y][0] == "0" else ""}' + f'{Style.DIM if board[x][y][0] == "0" else ""}' + f"{char} " + f"{Style.RESET_ALL}"
            
            #empty cell
            else:
                if [x,y] in valid:
                    buffer += f'{Back.GREEN if (x%2 == y%2) else Back.LIGHTGREEN_EX}{Fore.LIGHTBLACK_EX if (x%2 == y%2) else Fore.WHITE}  {Style.RESET_ALL}'
                else:
                    buffer += f'{Back.LIGHTBLACK_EX if (x%2 == y%2) else Back.WHITE}{Fore.LIGHTBLACK_EX if (x%2 == y%2) else Fore.WHITE}  {Style.RESET_ALL}'
                
        print(buffer)

    #timer sleep
    time.sleep(tSleep)

display(0)
while True:
    #select piece
    if keyboard.is_pressed('right'):
        select[1] = (select[1]+1)%len(pieceOrder[select[0]])
        display(0.125)

    if keyboard.is_pressed('left'):
        select[1] = (select[1]-1)%len(pieceOrder[select[0]])
        display(0.125)
    
    #if piece selected
    if keyboard.is_pressed('enter'):
        select[2] = 1

        #move piece
        oldPos = copy.deepcopy(pos[select[0]][pieceOrder[select[0]][select[1]]])
        currentPos = pos[select[0]][pieceOrder[select[0]][select[1]]]

        #check all valid options
        valid = []

        #rook
        if pieceOrder[select[0]][select[1]][0] == 'r':
            #down
            z = currentPos[0]-1
            while z >= 0:
                if board[z][currentPos[1]] != "":
                    if int(board[z][currentPos[1]][0]) != select[0]:
                        valid.append([z,currentPos[1]])
                    break
                valid.append([z,currentPos[1]])
                z -= 1
            
            #up
            z = currentPos[0]+1
            while z < 8:
                if board[z][currentPos[1]] != "":
                    if int(board[z][currentPos[1]][0]) != select[0]:
                        valid.append([z,currentPos[1]])
                    break
                valid.append([z,currentPos[1]])
                z += 1

            #right
            z = currentPos[1]-1
            while z >= 0:
                if board[currentPos[0]][z] != "":
                    if int(board[currentPos[0]][z][0]) != select[0]:
                        valid.append([currentPos[0],z])
                    break
                valid.append([currentPos[0],z])
                z -= 1

            #right
            z = currentPos[1]+1
            while z < 8:
                if board[currentPos[0]][z] != "":
                    if int(board[currentPos[0]][z][0]) != select[0]:
                        valid.append([currentPos[0],z])
                    break
                valid.append([currentPos[0],z])
                z += 1

        #knight
        elif pieceOrder[select[0]][select[1]][0] == 'n':
            if (oldPos[0] - 2 > -1 and oldPos[1] - 1 > -1) and (board[oldPos[0]-2][oldPos[1]-1] == "" or board[oldPos[0]-2][oldPos[1]-1][0] != str(select[0])):
                valid.append([oldPos[0]-2,oldPos[1]-1])
            if (oldPos[0] - 1 > -1 and oldPos[1] - 2 > -1) and (board[oldPos[0]-1][oldPos[1]-2] == "" or board[oldPos[0]-1][oldPos[1]-2][0] != str(select[0])):
                valid.append([oldPos[0]-1,oldPos[1]-2])
            if (oldPos[0] - 2 > -1 and oldPos[1] + 1 < 8) and (board[oldPos[0]-2][oldPos[1]+1] == "" or board[oldPos[0]-2][oldPos[1]+1][0] != str(select[0])):
                valid.append([oldPos[0]-2,oldPos[1]+1])
            if (oldPos[0] - 1 > -1 and oldPos[1] + 2 < 8) and (board[oldPos[0]-1][oldPos[1]+2] == "" or board[oldPos[0]-1][oldPos[1]+2][0] != str(select[0])):
                valid.append([oldPos[0]-1,oldPos[1]+2])
            if (oldPos[0] + 1 < 8 and oldPos[1] + 2 < 8) and (board[oldPos[0]+1][oldPos[1]+2] == "" or board[oldPos[0]+1][oldPos[1]+2][0] != str(select[0])):
                valid.append([oldPos[0]+1,oldPos[1]+2])
            if (oldPos[0] + 2 < 8 and oldPos[1] + 1 < 8) and (board[oldPos[0]+2][oldPos[1]+1] == "" or board[oldPos[0]+2][oldPos[1]+1][0] != str(select[0])):
                valid.append([oldPos[0]+2,oldPos[1]+1]) 
            if (oldPos[0] + 2 < 8 and oldPos[1] - 1 > -1) and (board[oldPos[0]+2][oldPos[1]-1] == "" or board[oldPos[0]+2][oldPos[1]-1][0] != str(select[0])):
                valid.append([oldPos[0]+2,oldPos[1]-1])                         
            if (oldPos[0] + 1 < 8 and oldPos[1] - 2 > -1) and (board[oldPos[0]+1][oldPos[1]-2] == "" or board[oldPos[0]+1][oldPos[1]-2][0] != str(select[0])):
                valid.append([oldPos[0]+1,oldPos[1]-2])  

        #bishop
        elif pieceOrder[select[0]][select[1]][0] == 'b':
            #down
            z = [currentPos[0]-1,currentPos[1]-1]
            while z[0] >= 0 and z[1] >= 0:
                if board[z[0]][z[1]] != "":
                    if int(board[z[0]][z[1]][0]) != select[0]:
                        valid.append(copy.deepcopy(z))
                    break
                valid.append(copy.deepcopy(z))
                z[0] -= 1
                z[1] -= 1
            
            #down
            z = [currentPos[0]+1,currentPos[1]-1]
            while z[0] <8 and z[1] >= 0:
                if board[z[0]][z[1]] != "":
                    if int(board[z[0]][z[1]][0]) != select[0]:
                        valid.append(copy.deepcopy(z))
                    break
                valid.append(copy.deepcopy(z))
                z[0] += 1
                z[1] -= 1

            #down
            z = [currentPos[0]-1,currentPos[1]+1]
            while z[0] >= 0 and z[1] < 8:
                if board[z[0]][z[1]] != "":
                    if int(board[z[0]][z[1]][0]) != select[0]:
                        valid.append(copy.deepcopy(z))
                    break
                valid.append(copy.deepcopy(z))
                z[0] -= 1
                z[1] += 1

            #down
            z = [currentPos[0]+1,currentPos[1]+1]
            while z[0] < 8 and z[1] < 8:
                if board[z[0]][z[1]] != "":
                    if int(board[z[0]][z[1]][0]) != select[0]:
                        valid.append(copy.deepcopy(z))
                    break
                valid.append(copy.deepcopy(z))
                z[0] += 1
                z[1] += 1
        
        #queen
        elif pieceOrder[select[0]][select[1]][0] == 'q':
            #down
            z = currentPos[0]-1
            while z >= 0:
                if board[z][currentPos[1]] != "":
                    if int(board[z][currentPos[1]][0]) != select[0]:
                        valid.append([z,currentPos[1]])
                    break
                valid.append([z,currentPos[1]])
                z -= 1
            
            #up
            z = currentPos[0]+1
            while z < 8:
                if board[z][currentPos[1]] != "":
                    if int(board[z][currentPos[1]][0]) != select[0]:
                        valid.append([z,currentPos[1]])
                    break
                valid.append([z,currentPos[1]])
                z += 1

            #right
            z = currentPos[1]-1
            while z >= 0:
                if board[currentPos[0]][z] != "":
                    if int(board[currentPos[0]][z][0]) != select[0]:
                        valid.append([currentPos[0],z])
                    break
                valid.append([currentPos[0],z])
                z -= 1

            #right
            z = currentPos[1]+1
            while z < 8:
                if board[currentPos[0]][z] != "":
                    if int(board[currentPos[0]][z][0]) != select[0]:
                        valid.append([currentPos[0],z])
                    break
                valid.append([currentPos[0],z])
                z += 1

            #down
            #down
            z = [currentPos[0]-1,currentPos[1]-1]
            while z[0] >= 0 and z[1] >= 0:
                if board[z[0]][z[1]] != "":
                    if int(board[z[0]][z[1]][0]) != select[0]:
                        valid.append(copy.deepcopy(z))
                    break
                valid.append(copy.deepcopy(z))
                z[0] -= 1
                z[1] -= 1
            
            #down
            z = [currentPos[0]+1,currentPos[1]-1]
            while z[0] <8 and z[1] >= 0:
                if board[z[0]][z[1]] != "":
                    if int(board[z[0]][z[1]][0]) != select[0]:
                        valid.append(copy.deepcopy(z))
                    break
                valid.append(copy.deepcopy(z))
                z[0] += 1
                z[1] -= 1

            #down
            z = [currentPos[0]-1,currentPos[1]+1]
            while z[0] >= 0 and z[1] < 8:
                if board[z[0]][z[1]] != "":
                    if int(board[z[0]][z[1]][0]) != select[0]:
                        valid.append(copy.deepcopy(z))
                    break
                valid.append(copy.deepcopy(z))
                z[0] -= 1
                z[1] += 1

            #down
            z = [currentPos[0]+1,currentPos[1]+1]
            while z[0] < 8 and z[1] < 8:
                if board[z[0]][z[1]] != "":
                    if int(board[z[0]][z[1]][0]) != select[0]:
                        valid.append(copy.deepcopy(z))
                    break
                valid.append(copy.deepcopy(z))
                z[0] += 1
                z[1] += 1
                
        #king
        elif pieceOrder[select[0]][select[1]][0] == 'k':
            if currentPos[0] > 0 and (board[currentPos[0]-1][currentPos[1]] == "" or board[currentPos[0]-1][currentPos[1]][0] != str(select[0])):
                valid.append([currentPos[0]-1,currentPos[1]])
            if currentPos[0] < 7 and (board[currentPos[0]+1][currentPos[1]] == "" or board[currentPos[0]+1][currentPos[1]][0] != str(select[0])):
                valid.append([currentPos[0]+1,currentPos[1]])
            if currentPos[1] > 0 and (board[currentPos[0]][currentPos[1]-1] == "" or board[currentPos[0]][currentPos[1]-1][0] != str(select[0])):
                valid.append([currentPos[0],currentPos[1]-1])
            if currentPos[1] < 7 and (board[currentPos[0]][currentPos[1]+1] == "" or board[currentPos[0]][currentPos[1]+1][0] != str(select[0])):
                valid.append([currentPos[0],currentPos[1]+1])
            if currentPos[0] > 0 and currentPos[1] > 0 and (board[currentPos[0]-1][currentPos[1]-1] == "" or board[currentPos[0]-1][currentPos[1]-1][0] != str(select[0])):
                valid.append([currentPos[0]-1,currentPos[1]-1])
            if currentPos[0] < 7 and currentPos[1] > 0 and (board[currentPos[0]+1][currentPos[1]-1] == "" or board[currentPos[0]+1][currentPos[1]-1][0] != str(select[0])):
                valid.append([currentPos[0]+1,currentPos[1]-1])
            if currentPos[0] > 0 and currentPos[1] < 7 and (board[currentPos[0]-1][currentPos[1]+1] == "" or board[currentPos[0]-1][currentPos[1]+1][0] != str(select[0])):
                valid.append([currentPos[0]-1,currentPos[1]+1])
            if currentPos[0] < 7 and currentPos[1] < 7 and (board[currentPos[0]+1][currentPos[1]+1] == "" or board[currentPos[0]+1][currentPos[1]+1][0] != str(select[0])):
                valid.append([currentPos[0]+1,currentPos[1]+1])

        #pawns
        else:
            #black moves
            if select[0] == 0:
                #first time move
                if oldPos[0] == 1:
                    while True:
                        if board[oldPos[0] + 1][oldPos[1]] == "":
                            valid.append([oldPos[0]+1,oldPos[1]])
                        else:
                            break

                        if board[oldPos[0] + 2][oldPos[1]] == "":
                            valid.append([oldPos[0]+2,oldPos[1]])

                        break
                
                #second time move
                else:
                    #straight
                    if oldPos[0] < 7 and board[oldPos[0] + 1][oldPos[1]] == "":
                        valid.append([oldPos[0]+1,oldPos[1]])
                        
                #diagonal
                if oldPos[0] < 7 and oldPos[1] < 7 and board[oldPos[0]+1][oldPos[1]+1] != "" and board[oldPos[0]+1][oldPos[1]+1][0] != str(select[0]):
                    valid.append([oldPos[0]+1, oldPos[1]+1])

                if oldPos[0] < 7 and oldPos[1] > 0 and board[oldPos[0]+1][oldPos[1]-1] != "" and board[oldPos[0]+1][oldPos[1]-1][0] != str(select[0]):
                    valid.append([oldPos[0]+1, oldPos[1]-1])
            
            else:
                #first time move
                if oldPos[0] == 6:
                    while True:
                        if board[oldPos[0] - 1][oldPos[1]] == "":
                            valid.append([oldPos[0]-1,oldPos[1]])
                        else:
                            break

                        if board[oldPos[0] - 2][oldPos[1]] == "":
                            valid.append([oldPos[0]-2,oldPos[1]])

                        break
                
                #second time move
                else:
                    #straight
                    if oldPos[0] > 0 and board[oldPos[0] - 1][oldPos[1]] == "":
                        valid.append([oldPos[0]-1,oldPos[1]])
                        
                #diagonal
                if oldPos[0] > 0 and oldPos[1] < 7 and board[oldPos[0]-1][oldPos[1]+1] != "" and board[oldPos[0]-1][oldPos[1]+1][0] != str(select[0]):
                    valid.append([oldPos[0]-1, oldPos[1]+1])

                if oldPos[0] > 0 and oldPos[1] > 0 and board[oldPos[0]-1][oldPos[1]-1] != "" and board[oldPos[0]-1][oldPos[1]-1][0] != str(select[0]):
                    valid.append([oldPos[0]-1, oldPos[1]-1])

        display(0.25)

        #move piece around after select
        while True:
            if keyboard.is_pressed('left'):
                currentPos[1] = (currentPos[1]-1)%8
                display(0.125)
            if keyboard.is_pressed('right'):
                currentPos[1] = (currentPos[1]+1)%8
                display(0.125)
            if keyboard.is_pressed('up'):
                currentPos[0] = (currentPos[0]-1)%8
                display(0.125)
            if keyboard.is_pressed('down'):
                currentPos[0] = (currentPos[0]+1)%8
                display(0.125)
            
            #confirm select
            if keyboard.is_pressed('enter'):
                #check through list and see if valid
                #if valid
                if currentPos in valid:
                    #set position
                    pos[select[0]][pieceOrder[select[0]][select[1]]] = currentPos

                    #kill piece
                    for x in pos[not select[0]]:
                        if pos[not select[0]][x] == currentPos:
                            pieceOrder[not select[0]].remove(x)

                    #special case for pawns reaching end and becoming queen
                    
                    
                    #new turn
                    select = [int(not select[0]),0,0]
                    valid = []
                    display(0.125)
                    break
                
                #otherwise
                else:
                    select[2] = 2
                    pos[select[0]][pieceOrder[select[0]][select[1]]] = oldPos
                    valid = []
                    display(0.125)
                    select[2] = 0
                    break
        
        valid = []