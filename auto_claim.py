#!/usr/bin/env python3
"""
Epic Games 自动领取脚本
使用 Playwright 模拟浏览器自动领取限免游戏
"""
import asyncio
import subprocess
from playwright.async_api import async_playwright

# Epic免费游戏页面URL
FREE_GAMES_URL = "https://www.epicgames.com/store/zh-CN/free-games"

async def auto_claim_epic_games():
    """自动领取Epic限免游戏"""
    print("🎮 启动Epic自动领取流程...")
    
    async with async_playwright() as p:
        # 启动Chromium浏览器
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context()
        page = await context.new_page()
        
        try:
            # 打开Epic免费游戏页面
            print(f"📂 打开Epic免费游戏页面...")
            await page.goto(FREE_GAMES_URL, timeout=60000)
            await page.wait_for_load_state("networkidle", timeout=60000)
            
            # 等待页面加载完成
            await asyncio.sleep(3)
            
            # 查找所有"获取"按钮
            # Epic的获取按钮文字可能是"获取"、"GET"、"FREE"等
            get_buttons = await page.query_selector_all('button:has-text("获取"), button:has-text("GET"), button:has-text("FREE"), button[data-testid="purchase-button"]')
            
            print(f"🔍 找到 {len(get_buttons)} 个获取按钮")
            
            claimed_count = 0
            for i, button in enumerate(get_buttons):
                try:
                    # 获取按钮文字
                    button_text = await button.inner_text()
                    print(f"  [{i+1}] 按钮文字: {button_text}")
                    
                    # 检查是否已经领取（按钮可能是"已拥有"等）
                    if "已拥有" in button_text or "OWNED" in button_text.upper():
                        print(f"  ✅ 已领取，跳过")
                        continue
                    
                    # 点击获取按钮
                    print(f"  ⏳ 正在点击获取...")
                    await button.click()
                    await asyncio.sleep(2)
                    
                    # 检查是否需要确认订单
                    confirm_button = await page.query_selector('button:has-text("下订单"), button:has-text("确认"), button:has-text("ORDER")')
                    if confirm_button:
                        print(f"  ✅ 确认订单...")
                        await confirm_button.click()
                        await asyncio.sleep(2)
                    
                    claimed_count += 1
                    print(f"  🎉 领取成功!")
                    
                except Exception as e:
                    print(f"  ❌ 领取失败: {str(e)}")
                    continue
            
            print(f"\n🎉 总共领取了 {claimed_count} 个游戏!")
            return claimed_count
            
        except Exception as e:
            print(f"❌ 自动领取过程出错: {str(e)}")
            return 0
        finally:
            await browser.close()

def main():
    """主函数"""
    print("=" * 50)
    print("🎮 Epic Games 自动领取工具")
    print("=" * 50)
    
    # 运行异步函数
    result = asyncio.run(auto_claim_epic_games())
    
    if result > 0:
        print(f"\n✅ 成功领取 {result} 个游戏! 快去Epic库查看吧~")
    else:
        print("\n😔 没有领取到新游戏，可能都已经领过了~")

if __name__ == "__main__":
    main()
