import pygame, math
from sudoku_generator import generate_sudoku

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
ORANGE = (230, 120, 40)
DARK_ORANGE = (200, 90, 20)
BG_GREY = (230, 230, 230)

class Cell:

    def __init__(self, value, row, col, screen, editable):
        self.value = value
        self.row = row
        self.col = col
        self.screen = screen
        self.sketched_value = 0
        self.selected = False
        self.editable = editable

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

    def set_select(self,state):
        self.selected = state

class Board:
    """
    contains board object, full of little cells

    TODO:

    """

    def __init__(self, width, height, screen, inputboard, solution):
        self.width = width
        self.height = height
        self.screen = screen
        self.currentX = -1
        self.currentY = -1
        self.board = [[Cell(inputboard[y][x], y, x, self.screen, False) for x in range(self.width)] for y in range(self.height)]
        self.original_board = []
        for i in self.board:
            self.original_board.append(i)
        self.solution = solution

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
                self.board[i][j].draw()


    def select(self, row, col):
        self.board[self.currentY][self.currentX].set_select(False)
        self.currentX = col
        self.currentY = row
        self.board[row][col].set_select(True)

    def click(self,x,y):
        # size is 540
        return (math.floor(x/self.width), math.floor(y/self.height))
        # this feels too simple but ig that makes sense

    def clear(self):
        cell = self.board[self.currentY][self.currentX]
        if cell.editable:
            cell.set_cell_value(0)
            cell.set_sketched_value(0)

    def sketch(self, value):
        if self.board[self.currentY][self.currentX].editable:
            self.board[self.currentY][self.currentX].set_sketched_value(value)

    def place_number(self):
        cell = self.board[self.currentY][self.currentX]
        if cell.editable:
            cell.set_cell_value(cell.sketched_value)

    def reset_to_original(self):
        self.board = self.original_board

    def is_full(self):
        for row in range(len(self.board)):
            for col in range(len(self.board[row])):
                if self.board[row][col].value == 0:
                    return False

        return True #check_board for valid when get here

    def update_board(self):
        # display all the cell values? someone else do this lol
        self.draw()

    def check_board(self):
        for row in range(len(self.board)):
            for col in range(len(self.board[row])):
                if self.board[row][col].value != self.solution[row][col].value:
                    return False
        return True

    #def find_empty(self):
        # This function seems unneeded so im not making it


class Button:
    def __init__(self, x, y, w, h, text, font, screen):
        self.rect = pygame.Rect(x, y, w, h)
        self.text = text
        self.font = font
        self.screen = screen

    def draw(self, mouse_pos): 
        color = DARK_ORANGE if self.rect.collidepoint(mouse_pos) else ORANGE
        pygame.draw.rect(self.screen, color, self.rect, border_radius=10) # fills button color
        pygame.draw.rect(self.screen, BLACK, self.rect, 2, border_radius=10) # creates button border

        text_surf = self.font.render(self.text, True, WHITE) # renders text
        text_rect = text_surf.get_rect(center=self.rect.center) # centers text
        self.screen.blit(text_surf, text_rect)

    def is_clicked(self, mouse_pos):
        return self.rect.collidepoint(mouse_pos)    

def main():
    try:
        pygame.init()

        # Screen Settings and Info
        gameBoard = Board()
        WIDTH, HEIGHT = 540, 600
        SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Sudoku")

         # Fonts
        title_font = pygame.font.Font(None, 64)
        button_font = pygame.font.Font(None, 36)


        # Gameplay
        gameState = "start"
        difficulty = None
        play = True

        # Buttons
        easy_button = Button(170, 300, 200, 50, "EASY", button_font, SCREEN)
        medium_button = Button(170, 370, 200, 50, "MEDIUM", button_font, SCREEN)
        hard_button = Button(170, 440, 200, 50, "HARD", button_font, SCREEN)

        while play:
            mouse_pos = pygame.mouse.get_pos()
            SCREEN.fill(WHITE)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    play = False

            if gameState == "start":
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    if easy_button.is_clicked(mouse_pos):
                        difficulty = "easy"
                    elif medium_button.is_clicked(mouse_pos):
                        difficulty = "medium"
                    elif hard_button.is_clicked(mouse_pos):
                        difficulty = "hard"

            # Drawing the buttons
            if gameState == "start":
                SCREEN.fill(BG_GREY)

                # Title
                title_surf = title_font.render("Sudoku", True, BLACK)
                title_rect = title_surf.get_rect(center=(WIDTH // 2, 180))
                SCREEN.blit(title_surf, title_rect)

                # Buttons
                easy_button.draw(mouse_pos)
                medium_button.draw(mouse_pos)
                hard_button.draw(mouse_pos)


    finally:
        pygame.quit()

main()