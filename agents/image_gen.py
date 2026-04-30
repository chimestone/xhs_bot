import os
import requests
from zhipuai import ZhipuAI
from config import ZHIPU_API_KEY, IMAGE_STYLE_SUFFIX, OUTPUT_DIR

client = ZhipuAI(api_key=ZHIPU_API_KEY)


def generate_images(image_descriptions: list[dict], topic: str) -> list[str]:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    saved_paths = []

    for i, img in enumerate(image_descriptions):
        prompt = f"{img['description']}，{IMAGE_STYLE_SUFFIX}"
        print(f"  生图 {i+1}/{len(image_descriptions)}: {img['description'][:30]}...")

        response = client.images.generations(
            model="cogview-3-flash",
            prompt=prompt
        )

        url = response.data[0].url
        img_path = os.path.join(OUTPUT_DIR, f"{topic}_{i+1}.png")

        img_data = requests.get(url).content
        with open(img_path, "wb") as f:
            f.write(img_data)

        print(f"  图片已保存: {img_path}")
        saved_paths.append(os.path.abspath(img_path))

    return saved_paths
