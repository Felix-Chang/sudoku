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
        y = self.row * cellSize
        x = self.col * cellSize

        if self.value != 0:
            font = pygame.font.Font(None, 40)
            text = font.render(str(self.value), True, (255, 255, 255))

            textRect = text.get_rect(center=(x + cellSize // 2, y + cellSize // 2))
            self.screen.blit(text, textRect)
        elif self.sketched_value != 0:
            font = pygame.font.Font(None, 40)
            text = font.render(str(self.sketched_value), True, (100, 100, 100))
            textRect = text.get_rect(center = (x + cellSize // 2, y + cellSize // 2))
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
        self.currentX = 1
        self.currentY = 1
        self.board = [[Cell(inputboard[y][x], y, x, self.screen, False) for x in range(self.width)] for y in range(self.height)]
        self.original_board = []
        for i in self.board:
            self.original_board.append(i)
        self.solution = solution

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
        WIDTH, HEIGHT = 540, 600
        SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
        bg = pygame.image.load("Gemini_Generated_Image_ljo2q2ljo2q2ljo2.png")
        bg = pygame.transform.scale(bg, (WIDTH, HEIGHT))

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

        board = Board(0, 0, screen, [], []) #PLACEHOLDER BOARD OBJECT NO TOUCH
        while play:
            mouse_pos = pygame.mouse.get_pos()
            SCREEN.blit(bg, (0, 0))
            screen.fill(WHITE)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    play = False

                    # click detection stage
                if gameState == "start":
                    if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                        if easy_button.is_clicked(mouse_pos):
                            solution, inputboard = generate_sudoku(9, 30)
                            board = Board(9, 9, screen, inputboard, solution)
                            gameState = "running"
                        elif medium_button.is_clicked(mouse_pos):
                            solution, inputboard = generate_sudoku(9, 40)
                            board = Board(9, 9, screen, inputboard, solution)
                            gameState = "running"
                        elif hard_button.is_clicked(mouse_pos):
                            solution, inputboard = generate_sudoku(9, 50)
                            board = Board(9, 9, screen, inputboard, solution)
                            gameState = "running"
                if gameState == "running":
                    if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                        y,x = board.click(event.pos[1], event.pos[0])
                        if y <= 8:
                            print(y,x)
                            board.select(y,x)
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
                        if event.key == pygame.K_HOME: # might be a different key
                            y,x = board.get_selected()
                            if y <= 8:
                                board.select(y,x-1)
                        if event.key == pygame.K_PAGEUP: # might be a different key
                            y,x = board.get_selected()
                            if y <= 8:
                                board.select(y+1,x)
                        if event.key == pygame.K_PAGEDOWN: # might be a different key
                            y,x = board.get_selected()
                            if y <= 8:
                                board.select(y-1,x)
                        if event.key == pygame.K_END: # might be a different key
                            y,x = board.get_selected()
                            if y <= 8:
                                board.select(y,x+1)
                        if event.key == pygame.K_BACKSPACE: # not listed but this is just for clearing
                            board.clear()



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
            else:
                reset_button.draw(mouse_pos)
                restart_button.draw(mouse_pos)
                exit_button.draw(mouse_pos)

                board.update_board()

            pygame.display.flip()

            pygame.display.flip()

    finally:
        pygame.quit()

main()
