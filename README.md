# 小红书编程科普自动发帖工作流

输入一句话 prompt，自动生成文案、AI配图，并发布到小红书。

## 效果

- 文案：GLM-4-Flash 生成小红书风格编程科普内容（标题 + 正文 + 话题标签）
- 配图：CogView-3-Flash 生成卡通简洁风格插图，数量由内容决定
- 发布：Playwright 全自动模拟浏览器发布到小红书创作者平台

## 环境要求

- Python 3.10+
- Chrome 浏览器

## 安装

```bash
pip install -r requirements.txt
playwright install chromium
```

## 配置

1. 复制 `.env` 文件并填入配置：

```
ZHIPU_API_KEY=你的智谱AI API Key
```

> 智谱AI注册地址：https://open.bigmodel.cn，新用户有免费额度

2. 保存小红书登录状态（只需执行一次）：

```bash
python save_login.py
```

浏览器会打开小红书创作者平台，手动登录后回到终端按回车，登录状态会保存到本地 `xhs_profile/` 目录。

## 使用

```bash
python main.py 介绍Python装饰器
```

或者直接运行后输入主题：

```bash
python main.py
# 请输入主题 prompt：介绍Python装饰器
```

## 项目结构

```
xhs_bot/
├── main.py              # 入口，输入prompt启动工作流
├── config.py            # 配置读取
├── save_login.py        # 首次登录小红书，保存登录状态
├── agents/
│   ├── writer.py        # GLM-4-Flash 文案生成
│   ├── image_gen.py     # CogView-3-Flash 生图
│   └── publisher.py     # Playwright 自动发布
├── output/              # 生成的图片临时存放（不进git）
├── xhs_profile/         # 小红书登录状态（不进git）
├── requirements.txt
└── .env                 # API Key（不进git）
```

## 注意事项

- 小红书登录状态会过期，过期后重新运行 `save_login.py` 即可
- 生成的图片保存在 `output/` 目录，每次运行会覆盖同名文件
- `xhs_profile/` 和 `.env` 已加入 `.gitignore`，不会提交到 git
