import json
from zhipuai import ZhipuAI
from config import ZHIPU_API_KEY

client = ZhipuAI(api_key=ZHIPU_API_KEY)

SYSTEM_PROMPT = """你是一个小红书编程科普博主，擅长用通俗易懂、卡通可爱的风格讲解编程知识。
你的任务是根据用户输入的主题，生成一篇完整的小红书帖子内容。

输出必须是合法的JSON格式，结构如下：
{
  "title": "帖子标题（吸引人，带emoji，不超过20字）",
  "content": "正文内容（通俗易懂，多用emoji，分段清晰，适合小红书风格，500字以内）",
  "tags": ["话题标签1", "话题标签2"],
  "images": [
    {"description": "第一张图的画面描述，用于AI生图"},
    {"description": "第二张图的画面描述，用于AI生图"}
  ]
}

图片数量根据内容决定，一般3-5张。每张图描述要具体，描述卡通插画场景，不要包含文字说明。
话题标签5-8个，包含编程相关和小红书热门标签。"""


def generate_post(prompt: str) -> dict:
    response = client.chat.completions.create(
        model="glm-4-flash",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": f"请为以下主题生成小红书帖子：{prompt}"}
        ]
    )

    raw = response.choices[0].message.content.strip()

    if raw.startswith("```"):
        raw = raw.split("```")[1]
        if raw.startswith("json"):
            raw = raw[4:]

    return json.loads(raw.strip())
