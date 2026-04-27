#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
UI模块 - 处理游戏界面绘制
"""
import pygame
from constants import (
    SCREEN_WIDTH, SCREEN_HEIGHT, TILE_SIZE,
    WHITE, BLACK, GRAY, LIGHT_GRAY, DARK_GRAY,
    RED, GREEN, BLUE, YELLOW, ORANGE,
    get_font, MENU, PLAYING, PAUSED, LEVEL_COMPLETE, GAME_COMPLETE,
    WALL_IMG, FLOOR_IMG, TARGET_IMG, BOX_IMG, BOX_ON_TARGET_IMG,
    PLAYER_IMG, PLAYER_ON_TARGET_IMG, BACKGROUND_IMG
)

class UIManager:
    """UI管理器"""
    
    def __init__(self, screen):
        """初始化UI管理器"""
        self.screen = screen
        self.images = {}
        self.font_small = get_font(24)
        self.font_medium = get_font(32)
        self.font_large = get_font(48)
        self.font_title = get_font(64)
    
    def load_images(self):
        """加载所有图像资源"""
        # 尝试加载图像，如果失败则创建默认图像
        image_paths = {
            'wall': WALL_IMG,
            'floor': FLOOR_IMG,
            'target': TARGET_IMG,
            'box': BOX_IMG,
            'box_on_target': BOX_ON_TARGET_IMG,
            'player': PLAYER_IMG,
            'player_on_target': PLAYER_ON_TARGET_IMG,
            'background': BACKGROUND_IMG,
        }
        
        for name, path in image_paths.items():
            try:
                self.images[name] = pygame.image.load(path).convert_alpha()
            except:
                # 如果加载失败，创建默认图像
                self.images[name] = self._create_default_image(name)
    
    def _create_default_image(self, name):
        """创建默认图像"""
        surface = pygame.Surface((TILE_SIZE, TILE_SIZE), pygame.SRCALPHA)
        
        if name == 'wall':
            # 墙壁 - 深色砖块样式
            surface.fill(DARK_GRAY)
            # 添加砖块线条
            pygame.draw.rect(surface, GRAY, (0, 0, TILE_SIZE//2, TILE_SIZE//2), 2)
            pygame.draw.rect(surface, GRAY, (TILE_SIZE//2, 0, TILE_SIZE//2, TILE_SIZE//2), 2)
            pygame.draw.rect(surface, GRAY, (0, TILE_SIZE//2, TILE_SIZE//2, TILE_SIZE//2), 2)
            pygame.draw.rect(surface, GRAY, (TILE_SIZE//2, TILE_SIZE//2, TILE_SIZE//2, TILE_SIZE//2), 2)
        
        elif name == 'floor':
            # 地板 - 浅棕色
            surface.fill(LIGHT_GRAY)
            # 添加一些纹理
            for i in range(0, TILE_SIZE, 8):
                pygame.draw.line(surface, GRAY, (i, 0), (i, TILE_SIZE), 1)
            for i in range(0, TILE_SIZE, 8):
                pygame.draw.line(surface, GRAY, (0, i), (TILE_SIZE, i), 1)
        
        elif name == 'target':
            # 目标点 - 红色圆圈
            surface.fill(LIGHT_GRAY)
            center = (TILE_SIZE // 2, TILE_SIZE // 2)
            radius = TILE_SIZE // 3
            pygame.draw.circle(surface, RED, center, radius, 4)
            pygame.draw.circle(surface, RED, center, radius - 6, 2)
        
        elif name == 'box':
            # 箱子 - 棕色箱子
            surface.fill(LIGHT_GRAY)
            margin = 4
            pygame.draw.rect(surface, BROWN, (margin, margin, TILE_SIZE - 2*margin, TILE_SIZE - 2*margin))
            pygame.draw.rect(surface, DARK_BROWN, (margin, margin, TILE_SIZE - 2*margin, TILE_SIZE - 2*margin), 3)
            # 添加X图案
            pygame.draw.line(surface, DARK_BROWN, (margin + 8, margin + 8), 
                           (TILE_SIZE - margin - 8, TILE_SIZE - margin - 8), 3)
            pygame.draw.line(surface, DARK_BROWN, (TILE_SIZE - margin - 8, margin + 8),
                           (margin + 8, TILE_SIZE - margin - 8), 3)
        
        elif name == 'box_on_target':
            # 箱子在目标点上 - 绿色箱子
            surface.fill(LIGHT_GRAY)
            # 目标点
            center = (TILE_SIZE // 2, TILE_SIZE // 2)
            radius = TILE_SIZE // 3
            pygame.draw.circle(surface, GREEN, center, radius, 2)
            # 箱子
            margin = 4
            pygame.draw.rect(surface, GREEN, (margin, margin, TILE_SIZE - 2*margin, TILE_SIZE - 2*margin))
            pygame.draw.rect(surface, DARK_GRAY, (margin, margin, TILE_SIZE - 2*margin, TILE_SIZE - 2*margin), 3)
            # 添加对勾图案
            pygame.draw.line(surface, WHITE, (margin + 12, margin + 28), 
                           (margin + 24, TILE_SIZE - margin - 12), 4)
            pygame.draw.line(surface, WHITE, (margin + 24, TILE_SIZE - margin - 12),
                           (TILE_SIZE - margin - 12, margin + 16), 4)
        
        elif name == 'player':
            # 玩家 - 蓝色圆形
            surface.fill(LIGHT_GRAY)
            center = (TILE_SIZE // 2, TILE_SIZE // 2)
            radius = TILE_SIZE // 3
            # 身体
            pygame.draw.circle(surface, BLUE, center, radius)
            pygame.draw.circle(surface, DARK_GRAY, center, radius, 2)
            # 眼睛
            pygame.draw.circle(surface, WHITE, (center[0] - 8, center[1] - 4), 6)
            pygame.draw.circle(surface, WHITE, (center[0] + 8, center[1] - 4), 6)
            pygame.draw.circle(surface, BLACK, (center[0] - 8, center[1] - 4), 3)
            pygame.draw.circle(surface, BLACK, (center[0] + 8, center[1] - 4), 3)
            # 嘴巴
            pygame.draw.arc(surface, BLACK, 
                           (center[0] - 12, center[1] + 2, 24, 16),
                           3.14, 0, 2)
        
        elif name == 'player_on_target':
            # 玩家在目标点上
            surface.fill(LIGHT_GRAY)
            # 目标点
            center = (TILE_SIZE // 2, TILE_SIZE // 2)
            radius = TILE_SIZE // 3
            pygame.draw.circle(surface, RED, center, radius, 2)
            # 玩家
            pygame.draw.circle(surface, BLUE, center, radius)
            pygame.draw.circle(surface, DARK_GRAY, center, radius, 2)
            # 眼睛
            pygame.draw.circle(surface, WHITE, (center[0] - 8, center[1] - 4), 6)
            pygame.draw.circle(surface, WHITE, (center[0] + 8, center[1] - 4), 6)
            pygame.draw.circle(surface, BLACK, (center[0] - 8, center[1] - 4), 3)
            pygame.draw.circle(surface, BLACK, (center[0] + 8, center[1] - 4), 3)
            # 嘴巴
            pygame.draw.arc(surface, BLACK, 
                           (center[0] - 12, center[1] + 2, 24, 16),
                           3.14, 0, 2)
        
        elif name == 'background':
            # 背景
            surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
            # 渐变背景
            for y in range(SCREEN_HEIGHT):
                color = (
                    max(0, 200 - y // 3),
                    max(0, 200 - y // 3),
                    max(0, 220 - y // 3)
                )
                pygame.draw.line(surface, color, (0, y), (SCREEN_WIDTH, y))
        
        return surface
    
    def draw_background(self):
        """绘制背景"""
        if 'background' in self.images:
            bg_image = self.images['background']
            # 缩放背景图像到屏幕大小
            scaled_bg = pygame.transform.scale(bg_image, (SCREEN_WIDTH, SCREEN_HEIGHT))
            self.screen.blit(scaled_bg, (0, 0))
        else:
            self.screen.fill(LIGHT_GRAY)
    
    def draw_tile(self, x, y, tile_type, offset_x=0, offset_y=0):
        """绘制单个瓦片"""
        rect = pygame.Rect(
            x * TILE_SIZE + offset_x,
            y * TILE_SIZE + offset_y,
            TILE_SIZE,
            TILE_SIZE
        )
        
        # 先绘制地板
        if 'floor' in self.images:
            floor_image = pygame.transform.scale(self.images['floor'], (TILE_SIZE, TILE_SIZE))
            self.screen.blit(floor_image, rect)
        else:
            pygame.draw.rect(self.screen, LIGHT_GRAY, rect)
        
        # 根据类型绘制其他元素
        if tile_type == 'wall' and 'wall' in self.images:
            wall_image = pygame.transform.scale(self.images['wall'], (TILE_SIZE, TILE_SIZE))
            self.screen.blit(wall_image, rect)
        elif tile_type == 'target' and 'target' in self.images:
            target_image = pygame.transform.scale(self.images['target'], (TILE_SIZE, TILE_SIZE))
            self.screen.blit(target_image, rect)
    
    def draw_menu(self):
        """绘制主菜单"""
        self.draw_background()
        
        # 标题
        title_text = self.font_title.render("SOKOBAN", True, BLUE)
        title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, 120))
        self.screen.blit(title_text, title_rect)
        
        subtitle = self.font_medium.render("Push Box Game", True, DARK_GRAY)
        subtitle_rect = subtitle.get_rect(center=(SCREEN_WIDTH // 2, 180))
        self.screen.blit(subtitle, subtitle_rect)
        
        # 菜单选项
        options = [
            "Press ENTER to Start",
            "Press ESC to Quit",
        ]
        
        for i, option in enumerate(options):
            text = self.font_small.render(option, True, BLACK)
            text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, 300 + i * 50))
            self.screen.blit(text, text_rect)
        
        # 控制说明
        controls = [
            "Arrow Keys / WASD: Move",
            "R: Restart Level",
            "Z: Undo Move",
            "P: Pause Game",
        ]
        
        for i, control in enumerate(controls):
            text = self.font_small.render(control, True, GRAY)
            text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, 420 + i * 35))
            self.screen.blit(text, text_rect)
    
    def draw_hud(self, level, steps, total_levels):
        """绘制游戏信息栏"""
        # 绘制半透明背景条
        hud_surface = pygame.Surface((SCREEN_WIDTH, 80), pygame.SRCALPHA)
        hud_surface.fill((0, 0, 0, 128))
        self.screen.blit(hud_surface, (0, 0))
        
        # 关卡信息
        level_text = self.font_medium.render(f"Level: {level + 1}/{total_levels}", True, WHITE)
        level_rect = level_text.get_rect(left=20, centery=40)
        self.screen.blit(level_text, level_rect)
        
        # 步数信息
        steps_text = self.font_medium.render(f"Steps: {steps}", True, WHITE)
        steps_rect = steps_text.get_rect(right=SCREEN_WIDTH - 20, centery=40)
        self.screen.blit(steps_text, steps_rect)
    
    def draw_pause_menu(self):
        """绘制暂停菜单"""
        # 半透明遮罩
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        self.screen.blit(overlay, (0, 0))
        
        # 标题
        pause_text = self.font_large.render("PAUSED", True, YELLOW)
        pause_rect = pause_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 80))
        self.screen.blit(pause_text, pause_rect)
        
        # 选项
        options = [
            "Press P to Resume",
            "Press R to Restart",
            "Press ESC to Quit",
        ]
        
        for i, option in enumerate(options):
            text = self.font_small.render(option, True, WHITE)
            text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + i * 50))
            self.screen.blit(text, text_rect)
    
    def draw_level_complete(self, level, steps):
        """绘制关卡完成界面"""
        # 半透明遮罩
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        self.screen.blit(overlay, (0, 0))
        
        # 标题
        complete_text = self.font_large.render("LEVEL COMPLETE!", True, GREEN)
        complete_rect = complete_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 100))
        self.screen.blit(complete_text, complete_rect)
        
        # 关卡和步数信息
        level_text = self.font_medium.render(f"Level {level + 1}", True, WHITE)
        level_rect = level_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 20))
        self.screen.blit(level_text, level_rect)
        
        steps_text = self.font_medium.render(f"Steps: {steps}", True, WHITE)
        steps_rect = steps_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 30))
        self.screen.blit(steps_text, steps_rect)
        
        # 继续提示
        continue_text = self.font_small.render("Press ENTER for Next Level", True, YELLOW)
        continue_rect = continue_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 100))
        self.screen.blit(continue_text, continue_rect)
    
    def draw_game_complete(self, total_steps):
        """绘制游戏通关界面"""
        # 半透明遮罩
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 200))
        self.screen.blit(overlay, (0, 0))
        
        # 标题
        congrats_text = self.font_title.render("CONGRATULATIONS!", True, YELLOW)
        congrats_rect = congrats_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 120))
        self.screen.blit(congrats_text, congrats_rect)
        
        complete_text = self.font_large.render("You Completed All Levels!", True, GREEN)
        complete_rect = complete_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50))
        self.screen.blit(complete_text, complete_rect)
        
        # 总步数
        steps_text = self.font_medium.render(f"Total Steps: {total_steps}", True, WHITE)
        steps_rect = steps_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 20))
        self.screen.blit(steps_text, steps_rect)
        
        # 提示
        options = [
            "Press ENTER to Play Again",
            "Press ESC to Quit",
        ]
        
        for i, option in enumerate(options):
            text = self.font_small.render(option, True, LIGHT_GRAY)
            text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 100 + i * 50))
            self.screen.blit(text, text_rect)
