#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
箱子类
"""
import pygame
from constants import TILE_SIZE, BOX, BOX_ON_TARGET

class Box:
    """箱子类"""
    
    def __init__(self, x=0, y=0):
        """初始化箱子"""
        self.x = x
        self.y = y
        self.on_target = False
        self.image = None
        self.image_on_target = None
    
    def load_images(self, box_image, box_on_target_image):
        """加载箱子图像"""
        self.image = pygame.transform.scale(box_image, (TILE_SIZE, TILE_SIZE))
        self.image_on_target = pygame.transform.scale(box_on_target_image, (TILE_SIZE, TILE_SIZE))
    
    def move(self, dx, dy):
        """移动箱子"""
        self.x += dx
        self.y += dy
    
    def get_position(self):
        """获取位置"""
        return (self.x, self.y)
    
    def set_position(self, x, y):
        """设置位置"""
        self.x = x
        self.y = y
    
    def draw(self, screen, offset_x=0, offset_y=0):
        """绘制箱子"""
        rect = pygame.Rect(
            self.x * TILE_SIZE + offset_x,
            self.y * TILE_SIZE + offset_y,
            TILE_SIZE,
            TILE_SIZE
        )
        if self.on_target and self.image_on_target:
            screen.blit(self.image_on_target, rect)
        elif self.image:
            screen.blit(self.image, rect)
    
    def get_state(self):
        """获取箱子状态（用于撤销）"""
        return {
            'x': self.x,
            'y': self.y,
            'on_target': self.on_target
        }
    
    def set_state(self, state):
        """设置箱子状态（用于撤销）"""
        self.x = state['x']
        self.y = state['y']
        self.on_target = state['on_target']
