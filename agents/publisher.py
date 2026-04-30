import time
from playwright.sync_api import sync_playwright

PROFILE_DIR = "xhs_profile"


def publish_to_xhs(title: str, content: str, tags: list[str], image_paths: list[str]):
    full_content = content + "\n\n" + " ".join([f"#{tag}" for tag in tags])

    with sync_playwright() as p:
        browser = p.chromium.launch_persistent_context(
            user_data_dir=PROFILE_DIR,
            headless=False,
            args=["--disable-blink-features=AutomationControlled"],
            ignore_default_args=["--enable-automation"]
        )

        page = browser.new_page()
        page.goto("https://creator.xiaohongshu.com/publish/publish")
        page.wait_for_load_state("domcontentloaded")
        time.sleep(3)

        # 点击"上传图文" tab
        tabs = page.locator(".creator-tab").all()
        for tab in tabs:
            if "图文" in tab.inner_text():
                tab.evaluate("el => el.click()")
                break
        time.sleep(2)

        # 上传图片
        upload_input = page.locator("input.upload-input[type='file']").first
        upload_input.set_input_files(image_paths)
        time.sleep(5)

        # 等待图片上传完成
        page.wait_for_selector(".img-container, .upload-img-container", timeout=30000)
        time.sleep(1)

        # 填写标题
        title_input = page.locator("input.d-text[type='text'][placeholder]").first
        title_input.click()
        title_input.fill(title)
        time.sleep(0.5)

        # 填写正文
        content_area = page.locator("div.tiptap.ProseMirror").first
        content_area.click()
        content_area.fill(full_content)
        time.sleep(0.5)

        # 点击发布
        publish_btn = page.locator("button.d-button").filter(has_text="发布").first
        publish_btn.click()
        time.sleep(3)

        print("发布成功！")
        browser.close()
