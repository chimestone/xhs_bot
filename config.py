import os
from dotenv import load_dotenv

load_dotenv()

ZHIPU_API_KEY = os.getenv("ZHIPU_API_KEY")
XHS_COOKIE = os.getenv("XHS_COOKIE")

IMAGE_STYLE_SUFFIX = "扁平化插画风格，卡通简洁，明亮色彩，可爱风，无文字"
OUTPUT_DIR = "output"
