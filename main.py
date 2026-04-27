#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
推箱子游戏主入口
"""
import pygame
import sys
import os

# 添加src目录到Python路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from game import SokobanGame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, FPS, WINDOW_TITLE

def main():
    """游戏主函数"""
    # 初始化Pygame
    pygame.init()
    
    # 创建游戏窗口
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption(WINDOW_TITLE)
    
    # 创建时钟对象
    clock = pygame.time.Clock()
    
    # 创建游戏实例
    game = SokobanGame(screen)
    
    # 游戏主循环
    running = True
    while running:
        # 处理事件
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            else:
                game.handle_event(event)
        
        # 更新游戏状态
        game.update()
        
        # 渲染游戏画面
        game.render()
        
        # 控制帧率
        clock.tick(FPS)
    
    # 退出Pygame
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
