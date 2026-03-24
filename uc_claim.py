#!/usr/bin/env python3
"""
Epic Games 自动领取脚本 - 使用undetected-chromedriver绕过Cloudflare
"""
import time
import undetected_chromedriver as uc

def main():
    print("=" * 50)
    print("🎮 Epic Games 自动领取工具 (反检测版)")
    print("=" * 50)
    
    # 配置反检测浏览器
    options = uc.ChromeOptions()
    options.add_argument('--headless=new')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    
    try:
        print("🚀 启动反检测浏览器...")
        driver = uc.Chrome(options=options, version_main=None)
        
        print("📂 打开Epic免费游戏页面...")
        driver.get("https://www.epicgames.com/store/zh-CN/free-games")
        
        # 等待Cloudflare验证通过
        print("⏳ 等待页面加载 (可能需要通过Cloudflare验证)...")
        time.sleep(15)  # 等待更长时间
        
        # 获取页面标题确认加载成功
        title = driver.title
        print(f"✅ 页面加载成功: {title}")
        
        # 查找获取按钮并点击
        # 这里添加领取逻辑...
        print("🎁 尝试查找免费游戏...")
        
        # 截图确认
        driver.save_screenshot("/tmp/epic_free_games.png")
        print("📸 截图保存到 /tmp/epic_free_games.png")
        
    except Exception as e:
        print(f"❌ 出错: {str(e)}")
        import traceback
        traceback.print_exc()
    finally:
        try:
            driver.quit()
        except:
            pass

if __name__ == "__main__":
    main()
