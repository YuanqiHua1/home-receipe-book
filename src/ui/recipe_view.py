from __future__ import annotations

from typing import Any, Optional

import streamlit as st

from src.image_service import get_display_image_path, replace_image, delete_image_file
from src.recipe_service import update_recipe, delete_recipe


def render_recipe_view(recipe: Any) -> dict:
    """渲染左图右文的菜谱详情页，并返回操作结果。"""
    result = {
        "closed": False,
        "deleted": False,
        "updated": False,
        "deleted_image_path": None,
    }

    if not recipe:
        st.warning("未找到对应菜谱。")
        return result

    st.divider()
    st.subheader(f"📘 {recipe['title']}")

    left, right = st.columns([1, 1])

    with left:
        st.markdown("### 左页：菜图")
        image_path = get_display_image_path(recipe["image_path"])
        if image_path:
            st.image(image_path, use_container_width=True)
        else:
            st.info("这道菜还没有图片")

    with right:
        st.markdown("### 右页：菜谱")
        st.markdown("#### 食材")
        st.write(recipe["ingredients"] or "暂无")

        st.markdown("#### 做法")
        st.write(recipe["steps"] or "暂无")

        st.markdown("#### 备注")
        st.write(recipe["notes"] or "暂无")

        with st.expander("编辑这道菜"):
            with st.form(f"edit_form_{recipe['id']}"):
                edit_title = st.text_input("菜名", value=recipe["title"])
                edit_image = st.file_uploader(
                    "更换图片（可选）",
                    type=["png", "jpg", "jpeg", "webp"],
                    key=f"edit_img_{recipe['id']}",
                )
                edit_ingredients = st.text_area("食材", value=recipe["ingredients"] or "")
                edit_steps = st.text_area("做法", value=recipe["steps"] or "")
                edit_notes = st.text_area("备注", value=recipe["notes"] or "")
                save_edit = st.form_submit_button("保存修改")

                if save_edit:
                    new_image_path = replace_image(recipe["image_path"], edit_image)
                    ok = update_recipe(
                        recipe_id=int(recipe["id"]),
                        title=edit_title.strip(),
                        image_path=new_image_path,
                        ingredients=edit_ingredients,
                        steps=edit_steps,
                        notes=edit_notes,
                    )
                    if ok:
                        st.success("已更新")
                        result["updated"] = True
                    else:
                        st.error("更新失败")

        col_a, col_b = st.columns(2)
        with col_a:
            if st.button("关闭菜谱", use_container_width=True, key=f"close_{recipe['id']}"):
                result["closed"] = True

        with col_b:
            if st.button("删除这道菜", use_container_width=True, key=f"delete_{recipe['id']}"):
                old_image_path = recipe["image_path"]
                ok = delete_recipe(int(recipe["id"]))
                if ok:
                    delete_image_file(old_image_path)
                    st.success("已删除")
                    result["deleted"] = True
                    result["deleted_image_path"] = old_image_path
                else:
                    st.error("删除失败")

    return result

