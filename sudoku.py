import copy

import pygame, math

from sudoku_generator import *

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
ORANGE = (230, 120, 40)
DARK_ORANGE = (200, 90, 20)
BG_GREY = (230, 230, 230)

class Cell:

    def __init__(self, value, row, col, screen):
        self.value = value
        self.row = row
        self.col = col
        self.screen = screen
        self.sketched_value = 0
        self.selected = False
        if value != 0:
            self.editable = False
        else:
            self.editable = True

    def set_cell_value(self, value):
        self.value = value

    def set_sketched_value(self, value):
        self.sketched_value = value

    def draw(self):
        size = 540
        cellSize = size/9
        y = self.row * cellSize
        x = self.col * cellSize

        if self.value != 0 and self.editable:
            font = pygame.font.Font(None, 40)
            text = font.render(str(self.value), True, (100, 100, 100))
            textRect = text.get_rect(center=(x + cellSize // 2, y + cellSize // 2))
            self.screen.blit(text, textRect)
        elif self.value != 0 and not self.editable:
            font = pygame.font.Font(None, 40)
            text = font.render(str(self.value), True, (0, 0, 0))
            textRect = text.get_rect(center=(x + cellSize // 2, y + cellSize // 2))
            self.screen.blit(text, textRect)
        elif self.sketched_value != 0 and self.editable:
            font = pygame.font.Font(None, 20)
            text = font.render(str(self.sketched_value), True, (100, 100, 100))
            textRect = text.get_rect(center = (x + cellSize // 4, y + cellSize // 4))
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

    def __init__(self, width, height, screen, inputboard):
        self.width = width
        self.height = height
        self.screen = screen
        self.currentX = 1
        self.currentY = 1
        self.board = [[Cell(inputboard[y][x], y, x, self.screen) for x in range(self.width)] for y in range(self.height)]
        self.original_board = inputboard

    def get_selected(self):
        return self.currentY, self.currentX

    def draw(self):
        # UI team pls do this idk pygame
        # draws the grid, with bolder lines for 3x3s, and draw all cells
        cellsize = 540/9
        for i in range(10):
            if i % 3 == 0:
                thickness = 4
            else:
                thickness = 1
            pygame.draw.line(self.screen, (0, 0, 0), (0, i * cellsize), (540, i * cellsize), thickness)
            pygame.draw.line(self.screen, (0, 0, 0), (i * cellsize, 0), (i * cellsize, 540), thickness)

        for i in range(9):
            for j in range(9):
                self.board[i][j].draw()


    def select(self, row, col):
        self.board[self.currentY][self.currentX].set_select(False)
        self.currentX = col
        self.currentY = row
        self.board[row][col].set_select(True)
        print(self.board[row][col].value)

    def click(self,y,x):
        # size is 540
        return (math.floor(y*self.height/540), math.floor(x*self.width/540))
        # this feels too simple but ig that makes sense

    def clear(self):
        cell = self.board[self.currentY][self.currentX]
        if cell.editable:
            cell.set_cell_value(0)
            cell.set_sketched_value(0)

    def sketch(self, value):
        cell = self.board[self.currentY][self.currentX]
        if cell.editable:
            cell.set_sketched_value(value)

    def place_number(self):
        cell = self.board[self.currentY][self.currentX]
        if cell.editable:
            cell.set_cell_value(cell.sketched_value)

    def reset_to_original(self):
        self.board = [[Cell(self.original_board[y][x], y, x, self.screen) for x in range(self.width)] for y in range(self.height)]

    def is_full(self):
        for row in range(len(self.board)):
            for col in range(len(self.board[row])):
                if self.board[row][col].value == 0:
                    return False

        return True #check_board for valid when get here

    def update_board(self):
        # display all the cell values? someone else do this lol
        self.draw()

    def check_board(self): # least favorite function
        for row in range(self.width):
            for col in range(self.height):
                for num in range(1,10):
                    if not self.is_valid(row, col, num):
                        return False
        return True

    def is_valid(self, row, col, num): # can't use SudokuGenerator's version because it's randomized each time and we dont have access to the un-removed one so brute force yay
        row_start = (row // 3) * 3
        col_start = (col // 3) * 3

        return (self.valid_in_row(row, num) and
                self.valid_in_col(col, num) and
                self.valid_in_box(row_start, col_start, num))
    def valid_in_box(self, row_start, col_start, num):
        for i in range(3):
            for j in range(3):
                if self.board[row_start+i][col_start+j] == num:
                    return False
        return True
    def valid_in_col(self, col, num):
        for row in range(self.width):
            if self.board[row][col] == num:
                return False
        return True
    def valid_in_row(self, row, num):
        return num not in self.board[row]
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

        width, height = 540, 640
        screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption("Sudoku")


         # Fonts
        title_font = pygame.font.Font(None, 64)
        button_font = pygame.font.Font(None, 36)


        # Gameplay
        gameState = "start"
        difficulty = 0
        play = True

        # Buttons
        easy_button = Button(170, 300, 200, 50, "EASY", button_font, screen)
        medium_button = Button(170, 370, 200, 50, "MEDIUM", button_font, screen)
        hard_button = Button(170, 440, 200, 50, "HARD", button_font, screen)

        reset_button = Button(0, 540, 150, 50, "RESET", button_font, screen)
        restart_button = Button(200, 540, 150, 50, "RESTART", button_font, screen)
        exit_button = Button(400, 540, 150, 50, "EXIT", button_font, screen)

        #board = Board(0, 0, screen, [], []) #PLACEHOLDER BOARD OBJECT NO TOUCH
        while play:
            mouse_pos = pygame.mouse.get_pos()
            screen.fill(WHITE)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    play = False

                    # click detection stage
                if gameState == "start":
                    if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                        if easy_button.is_clicked(mouse_pos):
                            inputboard = generate_sudoku(9, 3)
                            board = Board(9, 9, screen, inputboard)
                            gameState = "running"
                        elif medium_button.is_clicked(mouse_pos):
                            inputboard = generate_sudoku(9, 40)
                            board = Board(9, 9, screen, inputboard)
                            gameState = "running"
                        elif hard_button.is_clicked(mouse_pos):
                            inputboard = generate_sudoku(9, 50)
                            board = Board(9, 9, screen, inputboard)
                            gameState = "running"
                if gameState == "running":
                    if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                        y,x = board.click(event.pos[1], event.pos[0])
                        if y <= 8:
                            print(y,x)
                            board.select(y,x)
                        if reset_button.is_clicked(mouse_pos):
                            board.reset_to_original()
                        elif restart_button.is_clicked(mouse_pos):
                            gameState = "start"
                        elif exit_button.is_clicked(mouse_pos):
                            pygame.quit()
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_1:
                            board.sketch(1)
                        if event.key == pygame.K_2:
                            board.sketch(2)
                        if event.key == pygame.K_3:
                            board.sketch(3)
                        if event.key == pygame.K_4:
                            board.sketch(4)
                        if event.key == pygame.K_5:
                            board.sketch(5)
                        if event.key == pygame.K_6:
                            board.sketch(6)
                        if event.key == pygame.K_7:
                            board.sketch(7)
                        if event.key == pygame.K_8:
                            board.sketch(8)
                        if event.key == pygame.K_9:
                            board.sketch(9)
                        if event.key == pygame.K_RETURN:
                            board.place_number()
                        if event.key == pygame.K_LEFT: # might be a different key
                            y,x = board.get_selected()
                            if 0 <= y <= 8 and 1 <= x <= 8:
                                board.select(y,x-1)
                        if event.key == pygame.K_UP: # might be a different key
                            y,x = board.get_selected()
                            if 1 <= y <= 8 and 0 <= x <= 8:
                                board.select(y-1,x)
                        if event.key == pygame.K_DOWN: # might be a different key
                            y,x = board.get_selected()
                            if 0 <= y <= 7 and 0 <= x <= 8:
                                board.select(y+1,x)
                        if event.key == pygame.K_RIGHT: # might be a different key
                            y,x = board.get_selected()
                            if 0 <= y <= 8 and 0 <= x <= 7:
                                board.select(y,x+1)
                        if event.key == pygame.K_BACKSPACE: # not listed but this is just for clearing
                            board.clear()
                if gameState == "win":
                    if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                        if exit_button.is_clicked(mouse_pos):
                            pygame.quit()
                if gameState == "lose":
                    if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                        if restart_button.is_clicked(mouse_pos):
                            gameState = "start"


                # Drawing stage
            if gameState == "start":
                screen.fill(BG_GREY)

                # Title
                title_surf = title_font.render("Sudoku", True, BLACK)
                title_rect = title_surf.get_rect(center=(width // 2, 180))
                screen.blit(title_surf, title_rect)

                # Buttons
                easy_button.draw(mouse_pos)
                medium_button.draw(mouse_pos)
                hard_button.draw(mouse_pos)
            if gameState == "running":
                reset_button.draw(mouse_pos)
                restart_button.draw(mouse_pos)
                exit_button.draw(mouse_pos)

                board.update_board()
                if board.is_full():
                    if board.check_board():
                        gameState = "win"
                        print("win")
                    else:
                        gameState = "lose"
                        print("lose")
            if gameState == "win":
                title_surf = title_font.render("Game Won!", True, BLACK)
                title_rect = title_surf.get_rect(center=(width // 2, 180))
                screen.blit(title_surf, title_rect)
                exit_button.draw(mouse_pos)
            if gameState == "lose":
                title_surf = title_font.render("Game Over, L", True, BLACK)
                title_rect = title_surf.get_rect(center=(width // 2, 180))
                screen.blit(title_surf, title_rect)
                restart_button.draw(mouse_pos)

            pygame.display.flip()


    finally:
        pygame.quit()

main()