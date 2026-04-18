from __future__ import annotations

import os
from datetime import datetime
from pathlib import Path
from typing import Optional

from src.database import BASE_DIR, DATA_DIR


IMAGE_DIR = DATA_DIR / "images"
ASSETS_DIR = BASE_DIR / "assets"
DEFAULT_COVER_PATH = ASSETS_DIR / "default_cover.png"


def ensure_image_dir() -> None:
    """确保图片目录存在。"""
    IMAGE_DIR.mkdir(parents=True, exist_ok=True)


def get_default_cover_path() -> Optional[str]:
    """返回默认占位图路径；如果不存在则返回 None。"""
    if DEFAULT_COVER_PATH.exists():
        return str(DEFAULT_COVER_PATH)
    return None


def image_exists(image_path: Optional[str]) -> bool:
    """判断图片路径是否有效且文件存在。"""
    return bool(image_path and Path(image_path).exists())


def save_uploaded_image(uploaded_file) -> Optional[str]:
    """保存 Streamlit 上传的图片文件，返回保存后的路径。"""
    if uploaded_file is None:
        return None

    ensure_image_dir()

    timestamp = datetime.now().strftime("%Y%m%d%H%M%S%f")
    original_name = Path(uploaded_file.name).name.replace(" ", "_")
    file_path = IMAGE_DIR / f"{timestamp}_{original_name}"

    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    return str(file_path)


def delete_image_file(image_path: Optional[str]) -> bool:
    """删除图片文件；删除成功返回 True。"""
    if not image_path:
        return False

    path = Path(image_path)
    if not path.exists() or not path.is_file():
        return False

    try:
        path.unlink()
        return True
    except OSError:
        return False


def replace_image(old_image_path: Optional[str], uploaded_file) -> Optional[str]:
    """替换旧图片：先保存新图，再尝试删除旧图，最后返回新图路径。"""
    if uploaded_file is None:
        return old_image_path

    new_image_path = save_uploaded_image(uploaded_file)

    # 避免误删默认图
    default_cover = get_default_cover_path()
    if old_image_path and old_image_path != default_cover:
        delete_image_file(old_image_path)

    return new_image_path


def get_display_image_path(image_path: Optional[str]) -> Optional[str]:
    """返回可展示的图片路径：优先真实图片，否则使用默认占位图。"""
    if image_exists(image_path):
        return image_path
    return get_default_cover_path()


if __name__ == "__main__":
    ensure_image_dir()
    print(f"图片目录已就绪: {IMAGE_DIR}")
    print(f"默认占位图: {get_default_cover_path()}")
