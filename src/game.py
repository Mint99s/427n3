#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
游戏主类
"""
import pygame
from constants import (
    SCREEN_WIDTH, SCREEN_HEIGHT, TILE_SIZE,
    MENU, PLAYING, PAUSED, LEVEL_COMPLETE, GAME_COMPLETE,
    DIRECTION_MAP
)
from game_logic import GameLogic
from ui_manager import UIManager

class SokobanGame:
    """推箱子游戏主类"""
    
    def __init__(self, screen):
        """初始化游戏"""
        self.screen = screen
        self.game_logic = GameLogic()
        self.ui_manager = UIManager(screen)
        
        # 游戏状态
        self.state = MENU
        self.total_steps = 0
        
        # 加载图像
        self.ui_manager.load_images()
        
        # 加载游戏对象的图像
        self._load_game_objects_images()
    
    def _load_game_objects_images(self):
        """加载游戏对象的图像"""
        # 加载玩家图像
        if self.game_logic.player:
            self.game_logic.player.load_images(
                self.ui_manager.images.get('player'),
                self.ui_manager.images.get('player_on_target')
            )
        
        # 加载箱子图像
        for box in self.game_logic.boxes:
            box.load_images(
                self.ui_manager.images.get('box'),
                self.ui_manager.images.get('box_on_target')
            )
    
    def handle_event(self, event):
        """处理事件"""
        if event.type == pygame.KEYDOWN:
            # 根据当前状态处理不同的按键
            if self.state == MENU:
                self._handle_menu_input(event.key)
            elif self.state == PLAYING:
                self._handle_playing_input(event.key)
            elif self.state == PAUSED:
                self._handle_paused_input(event.key)
            elif self.state == LEVEL_COMPLETE:
                self._handle_level_complete_input(event.key)
            elif self.state == GAME_COMPLETE:
                self._handle_game_complete_input(event.key)
    
    def _handle_menu_input(self, key):
        """处理菜单状态的输入"""
        if key == pygame.K_RETURN or key == pygame.K_KP_ENTER:
            # 开始游戏
            self._start_game()
        elif key == pygame.K_ESCAPE:
            # 退出游戏 - 由主循环处理
            pass
    
    def _handle_playing_input(self, key):
        """处理游戏进行状态的输入"""
        # 移动控制
        if key in DIRECTION_MAP:
            dx, dy = DIRECTION_MAP[key]
            if self.game_logic.move_player(dx, dy):
                # 移动成功，检查是否完成关卡
                if self.game_logic.is_level_complete():
                    self._on_level_complete()
        # 撤销
        elif key == pygame.K_z or key == pygame.K_Z:
            self.game_logic.undo()
        # 重开
        elif key == pygame.K_r or key == pygame.K_R:
            self.game_logic.reset_level()
            self._load_game_objects_images()
        # 暂停
        elif key == pygame.K_p or key == pygame.K_P:
            self.state = PAUSED
        # ESC返回菜单
        elif key == pygame.K_ESCAPE:
            self.state = MENU
    
    def _handle_paused_input(self, key):
        """处理暂停状态的输入"""
        # 继续游戏
        if key == pygame.K_p or key == pygame.K_P:
            self.state = PLAYING
        # 重开关卡
        elif key == pygame.K_r or key == pygame.K_R:
            self.game_logic.reset_level()
            self._load_game_objects_images()
            self.state = PLAYING
        # 返回菜单
        elif key == pygame.K_ESCAPE:
            self.state = MENU
    
    def _handle_level_complete_input(self, key):
        """处理关卡完成状态的输入"""
        if key == pygame.K_RETURN or key == pygame.K_KP_ENTER:
            # 进入下一关
            if self.game_logic.has_next_level():
                self.game_logic.next_level()
                self._load_game_objects_images()
                self.state = PLAYING
            else:
                # 没有下一关，游戏通关
                self.state = GAME_COMPLETE
    
    def _handle_game_complete_input(self, key):
        """处理游戏通关状态的输入"""
        if key == pygame.K_RETURN or key == pygame.K_KP_ENTER:
            # 重新开始游戏
            self._start_game()
        elif key == pygame.K_ESCAPE:
            # 返回菜单
            self.state = MENU
    
    def _start_game(self):
        """开始游戏"""
        self.game_logic.load_level(0)
        self._load_game_objects_images()
        self.total_steps = 0
        self.state = PLAYING
    
    def _on_level_complete(self):
        """关卡完成时调用"""
        self.total_steps += self.game_logic.steps
        self.state = LEVEL_COMPLETE
    
    def update(self):
        """更新游戏状态"""
        pass  # 游戏状态主要由事件驱动
    
    def render(self):
        """渲染游戏画面"""
        # 根据当前状态渲染不同的界面
        if self.state == MENU:
            self._render_menu()
        elif self.state == PLAYING:
            self._render_game()
        elif self.state == PAUSED:
            self._render_game()
            self.ui_manager.draw_pause_menu()
        elif self.state == LEVEL_COMPLETE:
            self._render_game()
            self.ui_manager.draw_level_complete(
                self.game_logic.current_level,
                self.game_logic.steps
            )
        elif self.state == GAME_COMPLETE:
            self._render_game()
            self.ui_manager.draw_game_complete(self.total_steps)
        
        # 更新显示
        pygame.display.flip()
    
    def _render_menu(self):
        """渲染菜单"""
        self.ui_manager.draw_menu()
    
    def _render_game(self):
        """渲染游戏画面"""
        # 绘制背景
        self.ui_manager.draw_background()
        
        # 计算地图偏移量，使地图居中
        map_width, map_height = self.game_logic.get_map_size()
        offset_x = (SCREEN_WIDTH - map_width * TILE_SIZE) // 2
        offset_y = (SCREEN_HEIGHT - map_height * TILE_SIZE) // 2 + 40  # 留出顶部HUD空间
        
        # 绘制地板和墙壁
        for y in range(map_height):
            for x in range(map_width):
                # 先绘制地板
                self.ui_manager.draw_tile(x, y, 'floor', offset_x, offset_y)
                
                # 绘制墙壁
                if self.game_logic.is_wall(x, y):
                    self.ui_manager.draw_tile(x, y, 'wall', offset_x, offset_y)
                
                # 绘制目标点（如果没有被箱子或玩家覆盖）
                if self.game_logic.is_target(x, y):
                    # 检查是否有箱子或玩家在目标点上
                    has_box = self.game_logic.get_box_at(x, y) is not None
                    has_player = (self.game_logic.player is not None and 
                                  self.game_logic.player.x == x and 
                                  self.game_logic.player.y == y)
                    
                    if not has_box and not has_player:
                        self.ui_manager.draw_tile(x, y, 'target', offset_x, offset_y)
        
        # 绘制箱子
        for box in self.game_logic.boxes:
            box.draw(self.screen, offset_x, offset_y)
        
        # 绘制玩家
        if self.game_logic.player:
            self.game_logic.player.draw(self.screen, offset_x, offset_y)
        
        # 绘制HUD
        self.ui_manager.draw_hud(
            self.game_logic.current_level,
            self.game_logic.steps,
            self.game_logic.total_levels
        )
