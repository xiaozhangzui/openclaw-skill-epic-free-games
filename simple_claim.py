#!/usr/bin/env python3
"""
Epic Games 自动领取脚本 - 简化版
"""
import asyncio
from playwright.async_api import async_playwright

async def main():
    print("=" * 50)
    print("🎮 Epic Games 自动领取工具")
    print("=" * 50)
    
    async with async_playwright() as p:
        print("🚀 启动浏览器...")
        browser = await p.chromium.launch(
            headless=True,
            args=[
                '--disable-blink-features=AutomationControlled',
                '--no-sandbox',
                '--disable-dev-shm-usage',
                '--disable-gpu',
            ]
        )
        
        context = await browser.new_context(
            viewport={'width': 1920, 'height': 1080},
            locale='zh-CN',
            timezone_id='Asia/Shanghai',
            permissions=['notifications'],
            extra_http_headers={
                'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
            }
        )
        
        # 设置更真实的浏览器指纹
        await context.add_init_script("""
            Object.defineProperty(navigator, 'webdriver', {
                get: () => undefined
            });
        """)
        
        page = await context.new_page()
        
        try:
            print("📂 打开Epic免费游戏页面...")
            # 先访问Epic主页
            await page.goto("https://www.epicgames.com/", timeout=90000)
            await asyncio.sleep(5)
            
            # 然后跳转免费游戏页面
            await page.goto("https://www.epicgames.com/store/zh-CN/free-games", timeout=90000)
            
            print("⏳ 等待页面加载...")
            await page.wait_for_load_state("networkidle", timeout=30000)
            
            # 等待一下让Cloudflare验证
            await asyncio.sleep(15)
            
            # 截图看看页面情况
            await page.screenshot(path="/tmp/epic_test.png")
            print("📸 截图保存到 /tmp/epic_test.png")
            
            # 获取页面内容
            title = await page.title()
            print(f"✅ 页面标题: {title}")
            
            # 检查是否有Cloudflare验证
            cf_check = await page.query_selector("#cf-challenge-root, .cf-error-container")
            if cf_check:
                print("⚠️ 检测到Cloudflare验证页面")
            
            # 查找获取按钮
            buttons = await page.query_selector_all("button")
            print(f"🔍 找到 {len(buttons)} 个按钮")
            
            for i, btn in enumerate(buttons[:10]):
                try:
                    text = await btn.inner_text()
                    if text:
                        print(f"  按钮{i+1}: {text[:80]}")
                except:
                    pass
                
        except Exception as e:
            print(f"❌ 出错: {str(e)}")
            try:
                await page.screenshot(path="/tmp/epic_error.png")
            except:
                pass
        finally:
            await browser.close()

if __name__ == "__main__":
    asyncio.run(main())
