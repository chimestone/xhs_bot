import sys
import re
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from agents.writer import generate_post
from agents.image_gen import generate_images
from agents.publisher import publish_to_xhs


def run(prompt: str):
    print(f"\n开始处理：{prompt}\n")

    # Step 1: 生成文案
    print("Step 1: 生成文案...")
    post = generate_post(prompt)
    print(f"  标题: {post['title']}")
    print(f"  图片数量: {len(post['images'])} 张")

    # Step 2: 生成图片
    print("\nStep 2: 生成图片...")
    topic_slug = re.sub(r'\s+', '_', prompt)[:20]
    image_paths = generate_images(post["images"], topic_slug)

    # Step 3: 发布到小红书
    print("\nStep 3: 发布到小红书...")
    publish_to_xhs(
        title=post["title"],
        content=post["content"],
        tags=post["tags"],
        image_paths=image_paths
    )

    print("\n工作流完成！")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        prompt = input("请输入主题 prompt：")
    else:
        prompt = " ".join(sys.argv[1:])

    run(prompt)
