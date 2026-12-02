# 坦克大战（Python + Pygame）

一个使用 Python 和 Pygame 实现的经典坦克大战小游戏。

## 运行方式

1. 安装依赖：

```bash
pip install pygame
```

2. 运行游戏：

```bash
python tankgame.py
```

## 操作说明

- 方向键 / WASD：移动坦克
- 空格：发射子弹

## 文件说明

```
.
├── tankgame.py    # 主游戏（MainGame 类，含我方坦克、敌方坦克、子弹、爆炸、墙壁）
├── tankgame2.py   # 备用/改进版本
├── 3.py           # 素材/辅助脚本
├── *.png          # 坦克、子弹、爆炸、墙壁等游戏素材
└── README.md
```

## 技术要点

- 基于 `pygame` 的游戏循环与事件处理
- 面向对象设计：`MainGame` 主逻辑类，管理我方坦克、敌方坦克、子弹与碰撞
- 窗口大小 800×500

## 许可证

本项目仅用于学习与实验目的。
