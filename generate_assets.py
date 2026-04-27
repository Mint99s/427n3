#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
游戏素材生成器
使用Pygame生成PNG格式的游戏素材
"""
import pygame
import os

# 初始化Pygame
pygame.init()

# 颜色定义
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (128, 128, 128)
LIGHT_GRAY = (200, 200, 200)
DARK_GRAY = (64, 64, 64)
RED = (255, 0, 0)
GREEN = (0, 200, 0)
BLUE = (0, 100, 255)
YELLOW = (255, 255, 0)
ORANGE = (255, 165, 0)
BROWN = (139, 69, 19)
DARK_BROWN = (101, 67, 33)
LIGHT_BROWN = (205, 133, 63)
GOLD = (255, 215, 0)

# 瓦片大小
TILE_SIZE = 64

# 素材目录
ASSETS_DIR = os.path.join(os.path.dirname(__file__), 'assets')

def ensure_assets_dir():
    """确保素材目录存在"""
    if not os.path.exists(ASSETS_DIR):
        os.makedirs(ASSETS_DIR)

def save_surface(surface, filename):
    """保存表面为PNG文件"""
    filepath = os.path.join(ASSETS_DIR, filename)
    pygame.image.save(surface, filepath)
    print(f"Generated: {filepath}")

def create_wall_image():
    """创建墙壁图像"""
    surface = pygame.Surface((TILE_SIZE, TILE_SIZE), pygame.SRCALPHA)
    
    # 基础颜色
    base_color = (80, 80, 80)
    highlight = (120, 120, 120)
    shadow = (50, 50, 50)
    
    # 填充背景
    surface.fill(base_color)
    
    # 砖块纹理
    for row in range(2):
        for col in range(2):
            x = col * (TILE_SIZE // 2)
            y = row * (TILE_SIZE // 2)
            w = TILE_SIZE // 2
            h = TILE_SIZE // 2
            
            # 砖块主体
            pygame.draw.rect(surface, base_color, (x, y, w, h))
            # 高亮边缘（顶部和左侧）
            pygame.draw.line(surface, highlight, (x, y), (x + w - 1, y), 2)
            pygame.draw.line(surface, highlight, (x, y), (x, y + h - 1), 2)
            # 阴影边缘（底部和右侧）
            pygame.draw.line(surface, shadow, (x, y + h - 1), (x + w - 1, y + h - 1), 2)
            pygame.draw.line(surface, shadow, (x + w - 1, y), (x + w - 1, y + h - 1), 2)
    
    # 砖缝
    pygame.draw.line(surface, DARK_GRAY, (TILE_SIZE // 2, 0), (TILE_SIZE // 2, TILE_SIZE), 2)
    pygame.draw.line(surface, DARK_GRAY, (0, TILE_SIZE // 2), (TILE_SIZE, TILE_SIZE // 2), 2)
    
    save_surface(surface, 'wall.png')

def create_floor_image():
    """创建地板图像"""
    surface = pygame.Surface((TILE_SIZE, TILE_SIZE), pygame.SRCALPHA)
    
    # 基础颜色
    base_color = (190, 190, 190)
    line_color = (170, 170, 170)
    
    # 填充背景
    surface.fill(base_color)
    
    # 网格纹理
    for i in range(0, TILE_SIZE, 8):
        pygame.draw.line(surface, line_color, (i, 0), (i, TILE_SIZE), 1)
    for i in range(0, TILE_SIZE, 8):
        pygame.draw.line(surface, line_color, (0, i), (TILE_SIZE, i), 1)
    
    # 添加一些随机的小污点效果
    pygame.draw.circle(surface, (180, 180, 180), (15, 20), 3)
    pygame.draw.circle(surface, (175, 175, 175), (45, 40), 2)
    pygame.draw.circle(surface, (185, 185, 185), (30, 50), 2)
    
    save_surface(surface, 'floor.png')

def create_target_image():
    """创建目标点图像"""
    surface = pygame.Surface((TILE_SIZE, TILE_SIZE), pygame.SRCALPHA)
    
    # 地板背景
    base_color = (190, 190, 190)
    surface.fill(base_color)
    
    # 中心点
    center = (TILE_SIZE // 2, TILE_SIZE // 2)
    
    # 外层红色圆圈
    outer_radius = TILE_SIZE // 3
    pygame.draw.circle(surface, (200, 50, 50), center, outer_radius, 4)
    
    # 中层红色圆圈
    mid_radius = outer_radius - 8
    pygame.draw.circle(surface, (220, 80, 80), center, mid_radius, 3)
    
    # 内层填充
    inner_radius = mid_radius - 4
    pygame.draw.circle(surface, (240, 120, 120), center, inner_radius)
    
    # 中心点
    pygame.draw.circle(surface, (180, 30, 30), center, 4)
    
    save_surface(surface, 'target.png')

def create_box_image():
    """创建箱子图像"""
    surface = pygame.Surface((TILE_SIZE, TILE_SIZE), pygame.SRCALPHA)
    
    # 地板背景
    base_color = (190, 190, 190)
    surface.fill(base_color)
    
    # 箱子边距
    margin = 6
    box_rect = (margin, margin, TILE_SIZE - 2 * margin, TILE_SIZE - 2 * margin)
    
    # 箱子主体颜色
    box_color = (160, 100, 50)
    box_highlight = (200, 140, 90)
    box_shadow = (100, 60, 30)
    box_dark = (80, 50, 20)
    
    # 绘制箱子主体
    pygame.draw.rect(surface, box_color, box_rect)
    
    # 高光效果（顶部和左侧）
    pygame.draw.line(surface, box_highlight, 
                     (margin, margin), (TILE_SIZE - margin - 1, margin), 3)
    pygame.draw.line(surface, box_highlight,
                     (margin, margin), (margin, TILE_SIZE - margin - 1), 3)
    
    # 阴影效果（底部和右侧）
    pygame.draw.line(surface, box_shadow,
                     (margin, TILE_SIZE - margin - 1), (TILE_SIZE - margin - 1, TILE_SIZE - margin - 1), 3)
    pygame.draw.line(surface, box_shadow,
                     (TILE_SIZE - margin - 1, margin), (TILE_SIZE - margin - 1, TILE_SIZE - margin - 1), 3)
    
    # 箱子边框
    pygame.draw.rect(surface, box_dark, box_rect, 2)
    
    # X图案
    x1_start = (margin + 12, margin + 12)
    x1_end = (TILE_SIZE - margin - 12, TILE_SIZE - margin - 12)
    x2_start = (TILE_SIZE - margin - 12, margin + 12)
    x2_end = (margin + 12, TILE_SIZE - margin - 12)
    
    pygame.draw.line(surface, box_dark, x1_start, x1_end, 4)
    pygame.draw.line(surface, box_dark, x2_start, x2_end, 4)
    
    # X的高光
    pygame.draw.line(surface, box_highlight, 
                     (margin + 14, margin + 14), (TILE_SIZE - margin - 14, TILE_SIZE - margin - 14), 2)
    pygame.draw.line(surface, box_highlight,
                     (TILE_SIZE - margin - 14, margin + 14), (margin + 14, TILE_SIZE - margin - 14), 2)
    
    save_surface(surface, 'box.png')

def create_box_on_target_image():
    """创建箱子在目标点上的图像"""
    surface = pygame.Surface((TILE_SIZE, TILE_SIZE), pygame.SRCALPHA)
    
    # 地板背景
    base_color = (190, 190, 190)
    surface.fill(base_color)
    
    # 中心点
    center = (TILE_SIZE // 2, TILE_SIZE // 2)
    
    # 目标点背景（绿色）
    target_radius = TILE_SIZE // 3
    pygame.draw.circle(surface, (50, 180, 50), center, target_radius, 3)
    pygame.draw.circle(surface, (80, 200, 80), center, target_radius - 8)
    
    # 箱子边距
    margin = 6
    box_rect = (margin, margin, TILE_SIZE - 2 * margin, TILE_SIZE - 2 * margin)
    
    # 箱子主体颜色（绿色主题）
    box_color = (50, 160, 50)
    box_highlight = (100, 200, 100)
    box_shadow = (30, 100, 30)
    box_dark = (20, 80, 20)
    
    # 绘制箱子主体
    pygame.draw.rect(surface, box_color, box_rect)
    
    # 高光效果
    pygame.draw.line(surface, box_highlight, 
                     (margin, margin), (TILE_SIZE - margin - 1, margin), 3)
    pygame.draw.line(surface, box_highlight,
                     (margin, margin), (margin, TILE_SIZE - margin - 1), 3)
    
    # 阴影效果
    pygame.draw.line(surface, box_shadow,
                     (margin, TILE_SIZE - margin - 1), (TILE_SIZE - margin - 1, TILE_SIZE - margin - 1), 3)
    pygame.draw.line(surface, box_shadow,
                     (TILE_SIZE - margin - 1, margin), (TILE_SIZE - margin - 1, TILE_SIZE - margin - 1), 3)
    
    # 箱子边框
    pygame.draw.rect(surface, box_dark, box_rect, 2)
    
    # 对勾图案
    # 第一笔（左下到中间）
    p1 = (margin + 14, TILE_SIZE // 2 + 8)
    p2 = (TILE_SIZE // 2, TILE_SIZE - margin - 14)
    pygame.draw.line(surface, WHITE, p1, p2, 5)
    
    # 第二笔（中间到右上）
    p3 = (TILE_SIZE - margin - 14, margin + 14)
    pygame.draw.line(surface, WHITE, p2, p3, 5)
    
    # 对勾高光
    pygame.draw.line(surface, (200, 255, 200), p1, p2, 2)
    pygame.draw.line(surface, (200, 255, 200), p2, p3, 2)
    
    save_surface(surface, 'box_on_target.png')

def create_player_image():
    """创建玩家图像"""
    surface = pygame.Surface((TILE_SIZE, TILE_SIZE), pygame.SRCALPHA)
    
    # 地板背景
    base_color = (190, 190, 190)
    surface.fill(base_color)
    
    # 中心点
    center = (TILE_SIZE // 2, TILE_SIZE // 2)
    
    # 玩家身体
    body_radius = TILE_SIZE // 3
    body_color = (60, 120, 200)
    body_highlight = (100, 160, 240)
    body_shadow = (30, 80, 140)
    
    # 绘制身体主体
    pygame.draw.circle(surface, body_color, center, body_radius)
    
    # 高光效果
    pygame.draw.circle(surface, body_highlight, 
                       (center[0] - 8, center[1] - 8), body_radius // 3)
    
    # 边框
    pygame.draw.circle(surface, body_shadow, center, body_radius, 3)
    
    # 眼睛
    eye_offset = 10
    eye_y = center[1] - 5
    eye_radius = 6
    pupil_radius = 3
    
    # 左眼
    pygame.draw.circle(surface, WHITE, (center[0] - eye_offset, eye_y), eye_radius)
    pygame.draw.circle(surface, BLACK, (center[0] - eye_offset + 2, eye_y), pupil_radius)
    
    # 右眼
    pygame.draw.circle(surface, WHITE, (center[0] + eye_offset, eye_y), eye_radius)
    pygame.draw.circle(surface, BLACK, (center[0] + eye_offset + 2, eye_y), pupil_radius)
    
    # 眼睛高光
    pygame.draw.circle(surface, WHITE, (center[0] - eye_offset + 3, eye_y - 2), 2)
    pygame.draw.circle(surface, WHITE, (center[0] + eye_offset + 3, eye_y - 2), 2)
    
    # 嘴巴（微笑）
    mouth_rect = (center[0] - 12, center[1] + 4, 24, 14)
    pygame.draw.arc(surface, (40, 40, 40), mouth_rect, 3.14, 0, 3)
    
    save_surface(surface, 'player.png')

def create_player_on_target_image():
    """创建玩家在目标点上的图像"""
    surface = pygame.Surface((TILE_SIZE, TILE_SIZE), pygame.SRCALPHA)
    
    # 地板背景
    base_color = (190, 190, 190)
    surface.fill(base_color)
    
    # 中心点
    center = (TILE_SIZE // 2, TILE_SIZE // 2)
    
    # 目标点背景（红色）
    target_radius = TILE_SIZE // 3
    pygame.draw.circle(surface, (200, 50, 50), center, target_radius, 3)
    pygame.draw.circle(surface, (220, 80, 80), center, target_radius - 8)
    
    # 玩家身体
    body_radius = TILE_SIZE // 3
    body_color = (60, 120, 200)
    body_highlight = (100, 160, 240)
    body_shadow = (30, 80, 140)
    
    # 绘制身体主体
    pygame.draw.circle(surface, body_color, center, body_radius)
    
    # 高光效果
    pygame.draw.circle(surface, body_highlight, 
                       (center[0] - 8, center[1] - 8), body_radius // 3)
    
    # 边框
    pygame.draw.circle(surface, body_shadow, center, body_radius, 3)
    
    # 眼睛
    eye_offset = 10
    eye_y = center[1] - 5
    eye_radius = 6
    pupil_radius = 3
    
    # 左眼
    pygame.draw.circle(surface, WHITE, (center[0] - eye_offset, eye_y), eye_radius)
    pygame.draw.circle(surface, BLACK, (center[0] - eye_offset + 2, eye_y), pupil_radius)
    
    # 右眼
    pygame.draw.circle(surface, WHITE, (center[0] + eye_offset, eye_y), eye_radius)
    pygame.draw.circle(surface, BLACK, (center[0] + eye_offset + 2, eye_y), pupil_radius)
    
    # 眼睛高光
    pygame.draw.circle(surface, WHITE, (center[0] - eye_offset + 3, eye_y - 2), 2)
    pygame.draw.circle(surface, WHITE, (center[0] + eye_offset + 3, eye_y - 2), 2)
    
    # 嘴巴（微笑）
    mouth_rect = (center[0] - 12, center[1] + 4, 24, 14)
    pygame.draw.arc(surface, (40, 40, 40), mouth_rect, 3.14, 0, 3)
    
    save_surface(surface, 'player_on_target.png')

def create_background_image():
    """创建背景图像"""
    # 创建一个较大的背景，用于屏幕
    bg_width = 800
    bg_height = 600
    surface = pygame.Surface((bg_width, bg_height))
    
    # 创建渐变背景
    for y in range(bg_height):
        # 从浅到深的蓝色渐变
        ratio = y / bg_height
        r = int(210 - ratio * 30)
        g = int(210 - ratio * 30)
        b = int(230 - ratio * 20)
        color = (r, g, b)
        pygame.draw.line(surface, color, (0, y), (bg_width, y))
    
    # 添加一些装饰性的圆形
    import random
    random.seed(42)  # 固定种子以获得一致的效果
    
    for _ in range(15):
        x = random.randint(0, bg_width)
        y = random.randint(0, bg_height)
        radius = random.randint(20, 60)
        alpha = random.randint(10, 30)
        
        # 创建透明圆形
        circle_surface = pygame.Surface((radius * 2, radius * 2), pygame.SRCALPHA)
        pygame.draw.circle(circle_surface, 
                          (180, 180, 200, alpha),
                          (radius, radius), radius)
        surface.blit(circle_surface, (x - radius, y - radius))
    
    save_surface(surface, 'background.png')

def generate_all_assets():
    """生成所有素材"""
    print("Generating game assets...")
    print("-" * 50)
    
    ensure_assets_dir()
    
    create_wall_image()
    create_floor_image()
    create_target_image()
    create_box_image()
    create_box_on_target_image()
    create_player_image()
    create_player_on_target_image()
    create_background_image()
    
    print("-" * 50)
    print("All assets generated successfully!")

if __name__ == "__main__":
    generate_all_assets()
    pygame.quit()
