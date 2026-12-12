import time
import pygame as pg
from pygame import Surface
from src.asset_helper import asset_loader


class Game():
    def __init__(self, screen: Surface,
                 highscore: int, lives: int,
                 level: int, max_time: int):
        self.start = False
        self.pause = False
        self.highscore = highscore
        self.signal = 0
        self.index = 0
        self.live_lost = False
        self.cheat = False
        self.pacman_lives = lives
        self.live_list: list[int] = self.rameining_lives()
        self.screen = screen
        self.level = level
        self.max_time = max_time
        self.time = pg.time.get_ticks()
        self.pause_start = 0
        self.level_win = False
        self.level_lost = False
        self.cheat_time = False
        self.ghosts_arrived: set[str] = set()

        self.live_on_spirete = asset_loader("lives", "on", 20)
        self.live_off_spirete = asset_loader("lives", "off", 20)

    def rameining_lives(self) -> list[int]:
        lives = []
        for i in range(self.pacman_lives):
            lives.append(1)
        while len(lives) < 3:
            lives.append(0)
        lives.reverse()
        return lives

    def turn_on_cheat(self) -> None:
        self.cheat = True

    def add_points(self, points: int) -> None:
        self.highscore += points

    def game_info(self) -> tuple[bool, bool]:
        return self.start, self.pause

    def update_start(self) -> None:
        if self.start is False:
            self.start = True
            self.time = pg.time.get_ticks()
        elif self.start is True and self.pause is False:
            self.pause = True
            self.pause_start = pg.time.get_ticks()
        elif self.start is True and self.pause is True:
            self.pause = False
            self.time += pg.time.get_ticks() - self.pause_start
        time.sleep(0.2)

    def give_signal(self) -> None:
        self.signal = 1

    def reset_signal(self) -> None:
        self.signal = 0
        if len(self.ghosts_arrived) == 4:
            self.ghosts_arrived.clear()
            self.live_lost = False

    def update_edibility(self, edible_state: bool) -> bool:
        if edible_state is False:
            return True
        else:
            return False

    def display_highscore(self) -> None:
        pg.font.init()
        font = pg.font.SysFont("arial", 30)
        text = font.render(f"SCORE: {str(self.highscore)}", True, "white")
        self.screen.blit(text, (10, 10))

    def loose_lives(self) -> None:
        if self.pacman_lives > 0:
            self.pacman_lives -= 1
            self.live_list[self.live_list.index(1)] = 0
            self.live_lost = True
        else:
            self.level_loose()

    def display_Level(self) -> None:
        pg.font.init()
        font = pg.font.SysFont("arial", 20)
        text = font.render(f"LEVEL: {str(self.level)}", True, "white")
        self.screen.blit(text, (350, 10))
        if self.cheat:
            text = font.render(f"LEVEL: {str(self.level)} (CHEATMODE)",
                               True, "white")
            self.screen.blit(text, (350, 10))

    def diplay_lives(self) -> None:
        x = 700
        y = 25
        for live in self.live_list:
            if live == 1:
                image = self.live_on_spirete[0]
                rect = image.get_rect(center=(x, y))
            else:
                image = self.live_off_spirete[0]
                rect = image.get_rect(center=(x, y))
            x += 33
            self.screen.blit(image, rect)

    def level_endstate(self) -> None:
        self.level_win = True

    def level_loose(self) -> None:
        self.level_lost = True

    def cheat_mode(self, mode: str) -> None:
        if mode == "lives":
            self.pacman_lives = 3
            self.live_list = self.rameining_lives()
        elif mode == "time":
            self.cheat_time = not self.cheat_time
            if not self.cheat_time:
                self.time = pg.time.get_ticks()
        elif mode == "return":
            self.cheat = False
            self.cheat_time = False
            self.time = pg.time.get_ticks()

    def display_time(self) -> None:
        now = self.pause_start if self.pause else pg.time.get_ticks()
        if not self.cheat_time:
            if now < self.time + self.max_time * 1000:
                remaining_time = self.time + self.max_time * 1000 - now
                x = 700 * (remaining_time / (self.max_time * 1000))
                pg.draw.line(self.screen, ("green"),
                             (50, 775), (50 + x, 775), 25)
            else:
                self.level_loose()
