#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
游戏逻辑模块
"""
import copy
from constants import WALL, FLOOR, TARGET, BOX, BOX_ON_TARGET, PLAYER, PLAYER_ON_TARGET
from player import Player
from box import Box
from levels import get_level, get_total_levels

class GameLogic:
    """游戏逻辑类"""
    
    def __init__(self):
        """初始化游戏逻辑"""
        self.current_level = 0
        self.total_levels = get_total_levels()
        self.level_data = []
        self.walls = []
        self.targets = []
        self.player = None
        self.boxes = []
        self.steps = 0
        self.history = []
        self.max_history = 100
    
    def load_level(self, level_index):
        """加载指定关卡"""
        if level_index < 0 or level_index >= self.total_levels:
            return False
        
        self.current_level = level_index
        self.level_data = get_level(level_index)
        self.walls = []
        self.targets = []
        self.player = None
        self.boxes = []
        self.steps = 0
        self.history = []
        
        # 解析关卡数据
        for y, row in enumerate(self.level_data):
            for x, cell in enumerate(row):
                if cell == WALL:
                    self.walls.append((x, y))
                elif cell == TARGET:
                    self.targets.append((x, y))
                elif cell == PLAYER:
                    self.player = Player(x, y)
                elif cell == PLAYER_ON_TARGET:
                    self.player = Player(x, y)
                    self.player.on_target = True
                    self.targets.append((x, y))
                elif cell == BOX:
                    self.boxes.append(Box(x, y))
                elif cell == BOX_ON_TARGET:
                    box = Box(x, y)
                    box.on_target = True
                    self.boxes.append(box)
                    self.targets.append((x, y))
        
        return True
    
    def is_wall(self, x, y):
        """检查是否是墙壁"""
        return (x, y) in self.walls
    
    def is_target(self, x, y):
        """检查是否是目标点"""
        return (x, y) in self.targets
    
    def get_box_at(self, x, y):
        """获取指定位置的箱子"""
        for box in self.boxes:
            if box.x == x and box.y == y:
                return box
        return None
    
    def is_valid_position(self, x, y):
        """检查位置是否有效（在地图内，不是墙壁）"""
        # 检查是否在地图范围内
        if y < 0 or y >= len(self.level_data):
            return False
        if x < 0 or x >= len(self.level_data[y]):
            return False
        # 检查是否是墙壁
        if self.is_wall(x, y):
            return False
        return True
    
    def can_move_player(self, dx, dy):
        """检查玩家是否可以向指定方向移动"""
        if self.player is None:
            return False
        
        new_x = self.player.x + dx
        new_y = self.player.y + dy
        
        # 检查新位置是否有效
        if not self.is_valid_position(new_x, new_y):
            return False
        
        # 检查是否有箱子
        box_at_new_pos = self.get_box_at(new_x, new_y)
        if box_at_new_pos:
            # 有箱子，检查箱子是否可以被推动
            box_new_x = new_x + dx
            box_new_y = new_y + dy
            
            # 检查箱子新位置
            if not self.is_valid_position(box_new_x, box_new_y):
                return False
            # 检查箱子新位置是否有其他箱子
            if self.get_box_at(box_new_x, box_new_y):
                return False
        
        return True
    
    def move_player(self, dx, dy):
        """移动玩家"""
        if not self.can_move_player(dx, dy):
            return False
        
        # 保存当前状态到历史记录
        self.save_state()
        
        new_x = self.player.x + dx
        new_y = self.player.y + dy
        
        # 检查是否有箱子需要推动
        box_at_new_pos = self.get_box_at(new_x, new_y)
        if box_at_new_pos:
            # 推动箱子
            box_new_x = new_x + dx
            box_new_y = new_y + dy
            
            # 更新箱子位置
            box_at_new_pos.set_position(box_new_x, box_new_y)
            # 更新箱子的on_target状态
            box_at_new_pos.on_target = self.is_target(box_new_x, box_new_y)
        
        # 更新玩家位置
        self.player.set_position(new_x, new_y)
        # 更新玩家的on_target状态
        self.player.on_target = self.is_target(new_x, new_y)
        
        # 增加步数
        self.steps += 1
        
        return True
    
    def save_state(self):
        """保存当前游戏状态（用于撤销）"""
        if len(self.history) >= self.max_history:
            self.history.pop(0)
        
        state = {
            'player': self.player.get_state() if self.player else None,
            'boxes': [box.get_state() for box in self.boxes],
            'steps': self.steps
        }
        self.history.append(state)
    
    def undo(self):
        """撤销上一步操作"""
        if not self.history:
            return False
        
        state = self.history.pop()
        
        # 恢复玩家状态
        if self.player and state['player']:
            self.player.set_state(state['player'])
        
        # 恢复箱子状态
        if len(state['boxes']) == len(self.boxes):
            for box, box_state in zip(self.boxes, state['boxes']):
                box.set_state(box_state)
        
        # 恢复步数
        self.steps = state['steps']
        
        return True
    
    def reset_level(self):
        """重置当前关卡"""
        return self.load_level(self.current_level)
    
    def is_level_complete(self):
        """检查关卡是否完成"""
        # 所有箱子都在目标点上
        for box in self.boxes:
            if not box.on_target:
                return False
        return True
    
    def next_level(self):
        """进入下一关"""
        if self.current_level < self.total_levels - 1:
            return self.load_level(self.current_level + 1)
        return False
    
    def has_next_level(self):
        """检查是否有下一关"""
        return self.current_level < self.total_levels - 1
    
    def get_map_size(self):
        """获取地图尺寸"""
        if not self.level_data:
            return (0, 0)
        width = max(len(row) for row in self.level_data)
        height = len(self.level_data)
        return (width, height)
