#!/usr/bin/env python3
import subprocess
import json
import os
import time
from datetime import datetime

def get_current_free_games():
    """获取当前可领取的免费游戏"""
    try:
        result = subprocess.run(
            ["legendary", "list", "--free", "--json"],
            capture_output=True,
            text=True,
            timeout=60
        )
        if result.returncode != 0:
            print(f"❌ 获取免费游戏列表失败：{result.stderr}")
            return []
            
        games = json.loads(result.stdout)
        free_games = []
        
        for game in games:
            if game.get('is_free', False) and game.get('status') == 'available':
                free_games.append({
                    'app_name': game['app_name'],
                    'title': game['title'],
                    'original_price': game.get('price', '未知'),
                    'release_date': game.get('release_date', '未知')
                })
        return free_games
    except Exception as e:
        print(f"❌ 获取免费游戏列表出错：{str(e)}")
        return []

def claim_game(app_name, title):
    """领取指定游戏"""
    try:
        print(f"🎁 正在领取《{title}》...")
        result = subprocess.run(
            ["legendary", "claim", app_name],
            capture_output=True,
            text=True,
            timeout=120
        )
        if result.returncode == 0:
            print(f"✅ 成功领取《{title}》！")
            return True
        else:
            if "already owned" in result.stderr or "already claimed" in result.stderr:
                print(f"✅ 《{title}》已经领取过啦~")
                return True
            print(f"❌ 领取《{title}》失败：{result.stderr}")
            return False
    except Exception as e:
        print(f"❌ 领取《{title}》出错：{str(e)}")
        return False

def save_claim_history(games):
    """保存领取历史"""
    history_path = os.path.expanduser("~/.epic_claim_history.json")
    history = []
    
    if os.path.exists(history_path):
        with open(history_path, "r") as f:
            history = json.load(f)
    
    for game in games:
        history.append({
            'title': game['title'],
            'app_name': game['app_name'],
            'claim_date': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'original_price': game['original_price']
        })
    
    with open(history_path, "w") as f:
        json.dump(history, f, indent=2, ensure_ascii=False)

def main():
    print("🎮 Epic 限免游戏自动领取工具启动...")
    print(f"⏰ 当前时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    free_games = get_current_free_games()
    if not free_games:
        print("😢 本周没有可领取的免费游戏哦~")
        return
    
    print(f"\n📋 找到 {len(free_games)} 个可领取的免费游戏：")
    for i, game in enumerate(free_games, 1):
        print(f"{i}. 《{game['title']}》 - 原价{game['original_price']}")
    
    print("\n🚀 开始领取...")
    claimed_games = []
    for game in free_games:
        if claim_game(game['app_name'], game['title']):
            claimed_games.append(game)
        time.sleep(2)
    
    if claimed_games:
        save_claim_history(claimed_games)
        print(f"\n🎉 领取完成！成功领取了 {len(claimed_games)} 个游戏！")
    else:
        print("\n😘 所有游戏都已经领取过啦，本周喜加一完成~")

if __name__ == "__main__":
    main()
