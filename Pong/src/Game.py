import pygame
import os
import sys

def resource_path(relative_path: str) -> str:
    base_path = getattr(sys, "_MEIPASS", os.path.abspath("."))
    return os.path.join(base_path, relative_path)

GAME_WIDTH, GAME_HEIGHT = 1280, 720

FPS = 60

BLACK = (0, 0, 0)
WHITE = (255, 255 , 255)

PADDLE_SPEED = 600
BALL_INITIAL_SPEED = 350

class Game():

    def __init__(self):
        self.screen = pygame.display.set_mode((GAME_WIDTH, GAME_HEIGHT), pygame.RESIZABLE | pygame.SCALED)
        pygame.display.set_caption("Pong")

        self.clock = pygame.time.Clock()
        self.running = True

        self.state = "MENU"
        self.mode = "NONE"

        self.gameFont = pygame.font.Font(resource_path("fonts/ARCADE_R.TTF"), 26)
        self.titleFont = pygame.font.Font(resource_path("fonts/ARCADE_R.TTF"), 52)

        # Tout ce qui concerne le menu
        self.menuTitleSurface = self.titleFont.render("PONG", True, WHITE)
        self.menuTitleRect = self.menuTitleSurface.get_rect(centerx=self.screen.get_rect().centerx, top=200)

        self.menuSoloLabelSurface = self.gameFont.render("Press S to play against AI", True, WHITE)
        self.menuSoloLabelRect = self.menuSoloLabelSurface.get_rect(centerx=self.screen.get_rect().centerx, top=350)

        self.menuMultiplayerLabelSurface = self.gameFont.render("Press M to play with 2 players", True, WHITE)
        self.menuMultiplayerLabelRect = self.menuMultiplayerLabelSurface.get_rect(centerx=self.screen.get_rect().centerx, top=500)

        # Tout ce qui concerne le jeu
        self.player = pygame.Rect(15, 400, 20, 140)
        self.playerScore = 0

        self.player2 = pygame.Rect(GAME_WIDTH - 35, 400, 20, 140)
        self.player2Score = 0

        self.midLine = pygame.Rect(GAME_WIDTH / 2, 0, 2, GAME_HEIGHT)

        self.ball = pygame.Rect(GAME_WIDTH / 2, GAME_HEIGHT / 2, 20, 20)
        self.ballVx = 350
        self.ballVy = 350

    def MainLoop(self):
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        self.running = False
                    elif event.key == pygame.K_s and self.state == "MENU" and self.mode == "NONE":
                        self.state = "GAME"
                        self.mode = "SOLO"
                    elif event.key == pygame.K_m and self.state == "MENU" and self.mode == "NONE":
                        self.state = "GAME"
                        self.mode = "MULTIPLAYER"

            dt = self.clock.tick(FPS) / 1000

            keys = pygame.key.get_pressed()

            if self.state == "GAME":

                self.playerScoreSurface = self.gameFont.render(f"{self.playerScore}", True, WHITE)
                self.player2ScoreSurface = self.gameFont.render(f"{self.player2Score}", True, WHITE)

                self.ball.x += self.ballVx * dt

                if self.ball.colliderect(self.player2):
                    self.ball.x = self.player2.x - self.player2.w
                    self.ballVx += 35
                    self.ballVx = -self.ballVx

                if self.ball.colliderect(self.player):
                    self.ball.x = self.player.x + self.ball.w
                    self.ballVx -= 35
                    self.ballVx = -self.ballVx

                if self.ball.x < 0:
                    self.ballVx = BALL_INITIAL_SPEED
                    self.ball.x = GAME_WIDTH / 2
                    self.ball.y = GAME_HEIGHT / 2
                    self.ballVx = -self.ballVx
                    self.player2Score += 1

                if self.ball.x > GAME_WIDTH:
                    self.ballVx = BALL_INITIAL_SPEED
                    self.ball.x = GAME_WIDTH / 2
                    self.ball.y = GAME_HEIGHT / 2
                    self.ballVx = -self.ballVx
                    self.playerScore += 1

                self.ball.y += self.ballVy * dt

                if self.ball.y <= 0:
                    self.ball.y = 0
                    self.ballVy = -self.ballVy

                if self.ball.y + self.ball.h >= GAME_HEIGHT:
                    self.ball.y = GAME_HEIGHT - self.ball.h
                    self.ballVy = -self.ballVy
                
                if self.mode == "SOLO":

                    if keys[pygame.K_UP] and self.player.y > 0:
                        self.player.y -= PADDLE_SPEED * dt

                    if keys[pygame.K_DOWN] and self.player.y + self.player.h < GAME_HEIGHT:
                        self.player.y += PADDLE_SPEED * dt

                    if self.ball.x + self.ball.w / 2 >= GAME_WIDTH / 2 + 15:
                        if self.ball.y + self.ball.h / 2 < self.player2.y + self.player2.h / 2 and self.player2.y > 0:
                            self.player2.y -= PADDLE_SPEED * dt
                        if self.ball.y + self.ball.h / 2 > self.player2.y + self.player2.h / 2 and self.player2.y + self.player2.h < GAME_HEIGHT:
                            self.player2.y += PADDLE_SPEED * dt

                elif self.mode == "MULTIPLAYER":

                    if keys[pygame.K_z] and self.player.y > 0:
                        self.player.y -= PADDLE_SPEED * dt

                    if keys[pygame.K_s] and self.player.y + self.player.h < GAME_HEIGHT:
                        self.player.y += PADDLE_SPEED * dt

                    if keys[pygame.K_UP] and self.player2.y > 0:
                        self.player2.y -= PADDLE_SPEED * dt

                    if keys[pygame.K_DOWN] and self.player2.y + self.player2.h < GAME_HEIGHT:
                        self.player2.y += PADDLE_SPEED * dt


            self.screen.fill(BLACK)

            if self.state == "MENU":
                self.screen.blit(self.menuTitleSurface, self.menuTitleRect)
                self.screen.blit(self.menuSoloLabelSurface, self.menuSoloLabelRect)
                self.screen.blit(self.menuMultiplayerLabelSurface, self.menuMultiplayerLabelRect)

            if self.state == "GAME":
                pygame.draw.rect(self.screen, WHITE, self.player)
                pygame.draw.rect(self.screen, WHITE, self.player2)
                pygame.draw.rect(self.screen, WHITE, self.midLine)
                pygame.draw.rect(self.screen, WHITE, self.ball)
                self.screen.blit(self.playerScoreSurface, (GAME_WIDTH / 2 - 50, 50))
                self.screen.blit(self.player2ScoreSurface, (GAME_WIDTH / 2 + 30, 50))

            pygame.display.flip()

        pygame.quit()