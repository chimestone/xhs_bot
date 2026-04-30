import time
from playwright.sync_api import sync_playwright

PROFILE_DIR = "xhs_profile"

print("正在打开浏览器，请手动登录小红书...")
print("登录完成后回到终端按回车键保存登录状态")

with sync_playwright() as p:
    browser = p.chromium.launch_persistent_context(
        user_data_dir=PROFILE_DIR,
        headless=False,
        args=["--disable-blink-features=AutomationControlled"],
        ignore_default_args=["--enable-automation"]
    )

    page = browser.new_page()
    page.goto("https://creator.xiaohongshu.com")
    page.wait_for_load_state("networkidle")

    input("\n请在浏览器中完成登录，登录成功后回到这里按回车...")

    # 验证登录状态
    page.goto("https://creator.xiaohongshu.com/publish/publish")
    page.wait_for_load_state("networkidle")
    time.sleep(2)

    if "publish" in page.url:
        print("登录状态保存成功！")
    else:
        print("好像还没登录成功，请重试")

    browser.close()
