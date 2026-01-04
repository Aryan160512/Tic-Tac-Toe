import tkinter as tk

mode = ''

scores = {'X': 0, 
          'O': 0}
currentPlayer = 'X'

buttons = [[None, None, None]]*3
    
def mainWindow():
    window = tk.Tk()
    window.geometry('820x820')
    window.title('Tic Tac Toe')

    heading = tk.Label(window, text = 'Tic Tac Toe', width = 33, height = 2, font = ('Verdana', 30), bg = '#E8C537', fg = '#30323D')
    heading.pack()

    modeLabel = tk.Label(window, text = 'Choose a Mode', font = ('Verdana', 20))
    modeLabel.pack(pady = 10)

    singlePlayer = tk.Button(window, text = 'Single Player (Play against Bot)', font = ('Verdana', 20), command = singlePlayerMode)
    singlePlayer.pack(pady = 10)

    multiPlayer = tk.Button(window, text = 'Multi Player (Play against a friend)', font = ('Verdana', 20) , command = multiPlayerMode)
    multiPlayer.pack(pady = 10)

    window.mainloop()

def singlePlayerMode():
    global mode

    mode = 'single'
    startGame()

def multiPlayerMode():
    global mode

    mode = 'multi'
    startGame()

def startGame():
    secondaryWindow = tk.Tk()
    drawWidgets(secondaryWindow)

    secondaryWindow.mainloop()

def drawWidgets(gameWindow):
    global scores, scoreLabel

    scoreLabel = tk.Label(gameWindow, text = 'Score', width = 33, height = 2, font = ('Verdana', 32), bg = '#E8C537', fg = '#30323D')
    scoreLabel.grid(row = 0, column = 0, columnspan = 3)

    for row in range(3):
        for column in range(3):
            b = tk.Button(gameWindow, width = 11, height = 4, font = ('Verdana, 30'), relief = tk.SOLID, borderwidth = 1, command = lambda r = row, c = column: handleClick(r, c))
            b.grid(row = row + 1, column = column)

            buttons[row][column] = b

def handleClick(row, column):
     global currentPlayer

mainWindow()
