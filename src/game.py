import sys
import time
import os
import pygame
from pygame.math import Vector2
import random


pygame.font.init()
score_font = pygame.font.SysFont('Arial', 25)
pygame.init()
CellSize = 25
CellNum = 20
screen = pygame.display.set_mode((CellNum * CellSize, CellSize * CellNum))
clock = pygame.time.Clock()
original_img = pygame.image.load('assets/diamond.png').convert_alpha()
diamond_img = pygame.transform.scale(original_img, (CellSize, CellSize))


class Diamond: 
    def __init__(self):
        
        self.Randomize()
    
    def DrawDiamond(self):
        DiamondRect = pygame.Rect(int(self.pos.x * CellSize), int(self.pos.y * CellSize), CellSize, CellSize)
        screen.blit(diamond_img, DiamondRect)

    def Randomize(self):
        self.x = random.randint(0, CellNum - 1)
        self.y = random.randint(0, CellNum - 1)
        self.pos = Vector2(self.x , self.y)


class Snake:
    def __init__(self):
        self.body = [Vector2(5,10), Vector2(4,10), Vector2(3,10)]
        self.direction = Vector2(1,0)
        self.NewBlock = False

    def DrawSnake(self):
        for block in self.body:
            BlockRect = pygame.Rect(int(block.x * CellSize), int(block.y * CellSize), CellSize, CellSize)
            pygame.draw.rect(screen, (185, 115, 241), BlockRect, border_radius=7)

    def MoveSnake(self):
        if self.NewBlock == True:
            BodyCopy = self.body[ : ]
            BodyCopy.insert(0, BodyCopy[0] + self.direction )
            self.body = BodyCopy[:]
            self.NewBlock = False

        else:
            BodyCopy = self.body[ : -1 ]
            BodyCopy.insert(0, BodyCopy[0] + self.direction )
            self.body = BodyCopy[:]

    def AddBlock(self):
        self.NewBlock = True

class Main:
    def __init__(self):
        self.snake = Snake()
        self.diamond = Diamond()
        self.score = 0
        self.game_over_font = pygame.font.SysFont('Arial', 50)
        self.GameActive = True
        self.PlayAgainButton = Button(
            CellNum*CellSize//2 - 100,
            CellNum*CellSize//2 + 100,
            200, 50, 
            "Play Again",
            (50, 50, 50),
            (70, 70, 70)
        )


    
    def Update(self):
        if self.GameActive: 
            self.snake.MoveSnake()
            self.GainDiamond()
            self.CheckLose()

    def DrawSprites(self):
        self.diamond.DrawDiamond()
        self.snake.DrawSnake()
        self.ShowScore()
        if not self.GameActive:
            self.GameOver()

    def GainDiamond(self):
        if self.diamond.pos == self.snake.body[0]:
            self.diamond.Randomize()
            self.snake.AddBlock()
            self.score += 10

        for block in self.snake.body:
            if block == self.diamond.pos:
                self.diamond.Randomize()
    


    def GameOver(self):
        overlay = pygame.Surface((CellNum*CellSize, CellNum*CellSize), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        
        screen.blit(overlay, (0, 0))
        
        GameOverText = self.game_over_font.render("GAME OVER", True, (255, 0, 0))
        text_rect = GameOverText.get_rect(center=(CellNum*CellSize//2, CellNum*CellSize//2))
        screen.blit(GameOverText, text_rect)
        
        ScoreYext = score_font.render(f"Final Score: {self.score}", True, (255, 255, 255))
        ScoreRect = ScoreYext.get_rect(center=(CellNum*CellSize//2, CellNum*CellSize//2 + 50))
        screen.blit(ScoreYext, ScoreRect)

        self.PlayAgainButton.DrawButton(screen)


    def CheckLose(self):
        if not 0 <= self.snake.body[0].x < CellNum or not 0 <= self.snake.body[0].y < CellNum:
            self.GameActive = False
            self.GameOver()
        
        for block in self.snake.body[1: ]:
            if block == self.snake.body[0]:
                self.GameActive = False
                self.GameOver()
        

    def ShowScore(self):
        score_text = score_font.render(f'Score: {self.score}', True, (255, 255, 255))
        score_rect = score_text.get_rect(topright=(CellNum * CellSize - 10, 10))
        screen.blit(score_text, score_rect)

    def ResetGame(self):
        self.snake = Snake()
        self.diamond = Diamond()
        self.score = 0
        self.GameActive = True




class Button:
    def __init__(self, x, y, width, height, text, color, hover_color):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.color = color
        self.hover_color = hover_color
        self.is_hovered = False
        self.font = pygame.font.SysFont('Arial', 30)
    
    def DrawButton(self, surface):
        color = self.hover_color if self.is_hovered else self.color
        pygame.draw.rect(surface, color, self.rect, border_radius=10)
        pygame.draw.rect(surface, (255, 255, 255), self.rect, 2, border_radius=10)
        
        text_surf = self.font.render(self.text, True, (255, 255, 255))
        text_rect = text_surf.get_rect(center=self.rect.center)
        surface.blit(text_surf, text_rect)
    
    
    def IsClicked(self, mouse_pos, mouse_click):
        return self.rect.collidepoint(mouse_pos) and mouse_click


ScreenUpdate = pygame.USEREVENT
pygame.time.set_timer(ScreenUpdate, 150)

MainGame = Main()

while True:

    mouse_click = False
    mouse_pos = pygame.mouse.get_pos()


    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == ScreenUpdate:
            MainGame.Update()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                if MainGame.snake.direction.y != 1:
                    MainGame.snake.direction = Vector2(0,-1)
            
            elif event.key == pygame.K_DOWN:
                if MainGame.snake.direction.y != -1:
                    MainGame.snake.direction = Vector2(0, 1)
            
            elif event.key == pygame.K_RIGHT:
                if MainGame.snake.direction.x != -1:
                    MainGame.snake.direction = Vector2(1,0)

            elif event.key == pygame.K_LEFT:
                if MainGame.snake.direction.x != 1:
                    MainGame.snake.direction = Vector2(-1, 0)

        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                mouse_click = True


        if not MainGame.GameActive:
            #MainGame.play_again_button.check_hover(mouse_pos)
            if MainGame.PlayAgainButton.IsClicked(mouse_pos, mouse_click):
                MainGame.ResetGame()

    screen.fill((40, 40, 40))
    MainGame.DrawSprites()

    pygame.display.update()
    clock.tick(60)

