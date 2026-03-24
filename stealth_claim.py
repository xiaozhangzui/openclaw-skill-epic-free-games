#!/usr/bin/env python3
"""
Epic Games 自动领取脚本 - 使用playwright stealth模式
"""
import asyncio
from playwright.async_api import async_playwright
from playwright_stealth import stealth

async def main():
    print("=" * 50)
    print("🎮 Epic Games 自动领取工具 (Stealth版)")
    print("=" * 50)
    
    async with async_playwright() as p:
        print("🚀 启动浏览器...")
        browser = await p.chromium.launch(
            headless=True,
            args=[
                '--disable-blink-features=AutomationControlled',
                '--no-sandbox',
            ]
        )
        
        context = await browser.new_context(
            viewport={'width': 1920, 'height': 1080},
            user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        )
        
        page = await context.new_page()
        
        # 使用stealth模式
        await stealth(page)
        
        try:
            print("📂 打开Epic免费游戏页面...")
            await page.goto("https://www.epicgames.com/store/zh-CN/free-games", timeout=90000)
            
            print("⏳ 等待页面加载...")
            await page.wait_for_load_state("networkidle", timeout=30000)
            
            # 等待一下让Cloudflare验证
            await asyncio.sleep(10)
            
            # 截图看看页面情况
            await page.screenshot(path="/tmp/epic_test.png")
            print("📸 截图保存到 /tmp/epic_test.png")
            
            # 获取页面内容
            title = await page.title()
            print(f"✅ 页面标题: {title}")
            
            # 查找获取按钮
            buttons = await page.query_selector_all("button")
            print(f"🔍 找到 {len(buttons)} 个按钮")
            
            for i, btn in enumerate(buttons[:5]):
                text = await btn.inner_text()
                print(f"  按钮{i+1}: {text[:50] if text else '无文字'}")
                
        except Exception as e:
            print(f"❌ 出错: {str(e)}")
            await page.screenshot(path="/tmp/epic_error.png")
        finally:
            await browser.close()

if __name__ == "__main__":
    asyncio.run(main())
