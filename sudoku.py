import pygame
from sudoku_generator import generate_sudoku

class Cell:

    def __init__(self, value, row, col, screen):
        self.value = value
        self.row = row
        self.col = col
        self.screen = screen
        self.sketched_value = 0
        self.selected = False

    def set_cell_value(self, value):
        self.value = value

    def set_sketched_value(self, value):
        self.sketched_value = value

    def draw(self):
        size = 540
        cellSize = size/9
        x = self.row * cellSize
        y = self.col * cellSize

        if self.value != 0:
            font = pygame.font.Font(None, 40)
            text = self.font.render(str(self.value), True, (255, 255, 255))

            textRect = text.get_rect(x + cellSize // 2, y + cellSize // 2)
            self.screen.blit(text, textRect)
        elif self.sketched_value != 0:
            font = pygame.font.Font(None, 40)
            text = font.render(str(self.sketched_value), True, (100, 100, 100))
            textRect = text.get_rect(x + cellSize // 2, y + cellSize // 2)
            self.screen.blit(text, textRect)

        if self.selected:
            pygame.draw.rect(self.screen, (255, 0, 0), (x, y, cellSize, cellSize), 2)




# we need a board class

class Board:
    """
    contains board object, full of little cells

    TODO:

    """

    def __init__(self, width, height, screen, inputboard):
        self.width = width
        self.height = height
        self.screen = screen
        self.board = []
        for i in range(height):
            temp = []
            for l in range(width):
                temp.append(Cell(inputboard[i][l], i, l, self.screen))
            self.board.append(temp)


    def draw(self):
        # UI team pls do this idk pygame
        # draws the grid, with bolder lines for 3x3s, and draw all cells
        cellsize = self.width/9
        for i in range(10):
            if i % 3 == 0:
                thickness = 4
            else:
                thickness = 1
        pygame.draw.line(self.screen, (0, 0, 0), (0, i * cellsize), (self.width, i * cellsize), thickness)
        pygame.draw.line(self.screen, (0, 0, 0), (i * cellsize, 0), (i * cellsize, self.height), thickness)

        for i in range(9):
            for j in range(9):
                self.cells[i][j].draw()


    def select(self, row, col):
        # de-select all cells, then re-select the one at the location
        pass



def main():
    try: 
        pygame.init()

        # Start Screen


        # Grid info
        height = 600
        width = 540
        screen = pygame.display.set_mode((width, height))


        # Gameplay
        play = True
        while play:
            pass
    
    finally:
        pygame.quit()


main()