import pygame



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



#need main


