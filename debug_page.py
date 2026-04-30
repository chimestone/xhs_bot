import time
from playwright.sync_api import sync_playwright

PROFILE_DIR = "xhs_profile"

with sync_playwright() as p:
    browser = p.chromium.launch_persistent_context(
        user_data_dir=PROFILE_DIR,
        headless=False,
        args=["--disable-blink-features=AutomationControlled"],
        ignore_default_args=["--enable-automation"]
    )

    page = browser.new_page()
    page.goto("https://creator.xiaohongshu.com/publish/publish")
    page.wait_for_load_state("networkidle")
    time.sleep(2)

    # 点击图文tab
    tabs = page.locator(".creator-tab").all()
    for tab in tabs:
        if "图文" in tab.inner_text():
            tab.evaluate("el => el.click()")
            print("已点击图文tab")
            break
    time.sleep(2)

    # 上传一张测试图片
    test_images = [r"d:\myWorkSpace\xhs_bot\output\介绍Python装饰器_1.png"]
    if test_images:
        upload_input = page.locator("input.upload-input[type='file']").first
        upload_input.set_input_files(test_images)
        print(f"已上传图片: {test_images}")
        time.sleep(5)

    # 打印所有input和可编辑元素
    print("\n所有input:")
    for i, el in enumerate(page.locator("input").all()):
        try:
            print(f"  [{i}] type={el.get_attribute('type')} placeholder={el.get_attribute('placeholder')} class={el.get_attribute('class')}")
        except:
            pass

    print("\n所有contenteditable:")
    for i, el in enumerate(page.locator("[contenteditable]").all()):
        try:
            print(f"  [{i}] class={el.get_attribute('class')} placeholder={el.get_attribute('placeholder')}")
        except:
            pass

    print("\n所有textarea:")
    for i, el in enumerate(page.locator("textarea").all()):
        try:
            print(f"  [{i}] placeholder={el.get_attribute('placeholder')} class={el.get_attribute('class')}")
        except:
            pass

    browser.close()
