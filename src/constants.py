#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
游戏常量定义
"""
import os
import pygame

# 游戏基础配置
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
TILE_SIZE = 64
FPS = 60
WINDOW_TITLE = "Sokoban - Push Box Game"

# 颜色定义
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (128, 128, 128)
LIGHT_GRAY = (200, 200, 200)
DARK_GRAY = (64, 64, 64)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
ORANGE = (255, 165, 0)
BROWN = (139, 69, 19)
DARK_BROWN = (101, 67, 33)
LIGHT_BROWN = (205, 133, 63)

# 地图元素定义
WALL = '#'
FLOOR = ' '
TARGET = '.'
BOX = '$'
BOX_ON_TARGET = '*'
PLAYER = '@'
PLAYER_ON_TARGET = '+'

# 素材路径
ASSETS_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'assets')

# 素材文件路径
WALL_IMG = os.path.join(ASSETS_DIR, 'wall.png')
FLOOR_IMG = os.path.join(ASSETS_DIR, 'floor.png')
TARGET_IMG = os.path.join(ASSETS_DIR, 'target.png')
BOX_IMG = os.path.join(ASSETS_DIR, 'box.png')
BOX_ON_TARGET_IMG = os.path.join(ASSETS_DIR, 'box_on_target.png')
PLAYER_IMG = os.path.join(ASSETS_DIR, 'player.png')
PLAYER_ON_TARGET_IMG = os.path.join(ASSETS_DIR, 'player_on_target.png')
BACKGROUND_IMG = os.path.join(ASSETS_DIR, 'background.png')

# 字体
def get_font(size):
    """获取字体"""
    try:
        return pygame.font.Font(None, size)
    except:
        return pygame.font.SysFont('arial', size)

# 游戏状态
MENU = 'menu'
PLAYING = 'playing'
PAUSED = 'paused'
LEVEL_COMPLETE = 'level_complete'
GAME_COMPLETE = 'game_complete'

# 移动方向
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

# 方向映射
DIRECTION_MAP = {
    pygame.K_UP: UP,
    pygame.K_DOWN: DOWN,
    pygame.K_LEFT: LEFT,
    pygame.K_RIGHT: RIGHT,
    pygame.K_w: UP,
    pygame.K_s: DOWN,
    pygame.K_a: LEFT,
    pygame.K_d: RIGHT,
    pygame.K_W: UP,
    pygame.K_S: DOWN,
    pygame.K_A: LEFT,
    pygame.K_D: RIGHT,
}
