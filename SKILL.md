---
name: epic-free-games
description: Epic Games 每周限免游戏自动领取技能，支持定时自动领取
version: 1.0.0
author: 张太帅
tags: ["epic", "限免游戏", "喜加一", "游戏"]
---

# Epic 限免游戏自动领取技能

自动查询并领取Epic Games每周限免游戏，再也不会错过喜加一啦~

## 触发场景

当用户询问以下内容时使用：
- "今天Epic有什么免费游戏"
- "帮我领一下本周Epic限免"
- "Epic喜加一"

## 功能

### 1. 查询本周限免游戏
```bash
python3 claim_free_games.py
```

### 2. 手动领取本周限免（需要先登录legendary）
```bash
legendary auth  # 首次登录
python3 claim_free_games.py
```
