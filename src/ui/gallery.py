from __future__ import annotations

from typing import Sequence

import streamlit as st

from src.image_service import get_display_image_path


def render_recipe_gallery(
    recipes: Sequence,
    columns_per_row: int = 4,
    button_prefix: str = "open_recipe",
    empty_text: str = "还没有找到菜谱。可以先在左侧新增一个。",
) -> int | None:
    """渲染菜谱图片墙，并在点击时返回被选中的 recipe_id。"""
    if not recipes:
        st.info(empty_text)
        return None

    st.subheader("菜谱目录")
    grid_cols = st.columns(columns_per_row)

    selected_recipe_id = None

    for idx, recipe in enumerate(recipes):
        with grid_cols[idx % columns_per_row]:
            image_path = get_display_image_path(recipe["image_path"])

            if image_path:
                st.image(image_path, use_container_width=True)
            else:
                st.markdown(
                    """
                    <div style='height:180px;border:1px dashed #bbb;border-radius:12px;
                    display:flex;align-items:center;justify-content:center;'>暂无图片</div>
                    """,
                    unsafe_allow_html=True,
                )

            if st.button(
                f"打开：{recipe['title']}",
                key=f"{button_prefix}_{recipe['id']}",
                use_container_width=True,
            ):
                selected_recipe_id = int(recipe["id"])

    return selected_recipe_id
