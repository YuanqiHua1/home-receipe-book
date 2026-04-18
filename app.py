from __future__ import annotations

import streamlit as st

from src.database import init_db
from src.image_service import save_uploaded_image
from src.recipe_service import add_recipe, get_recipe, list_recipes
from src.ui import render_search_bar, render_recipe_gallery, render_recipe_view

# ---------- 基础配置 ----------
st.set_page_config(page_title="家庭菜谱册", layout="wide")
init_db()

if "selected_recipe_id" not in st.session_state:
    st.session_state.selected_recipe_id = None


# ---------- 页面头部 ----------
st.title("📖 家庭菜谱册")
st.caption("左边放菜图，右边看菜谱；支持搜索、点击打开、新增菜谱。")


# ---------- 侧边栏：新增菜谱 ----------
with st.sidebar:
    st.header("新增菜谱")
    with st.form("add_recipe_form", clear_on_submit=True):
        new_title = st.text_input("菜名")
        new_image = st.file_uploader("上传菜图", type=["png", "jpg", "jpeg", "webp"])
        new_ingredients = st.text_area("食材", placeholder="例如：\n鸡腿 2 个\n土豆 1 个\n生抽 2 勺")
        new_steps = st.text_area("做法", placeholder="例如：\n1. 鸡腿切块焯水\n2. 下锅翻炒\n3. 加调料焖 20 分钟")
        new_notes = st.text_area("备注", placeholder="例如：少辣版、孩子喜欢、多放点糖")
        submitted = st.form_submit_button("保存菜谱")

        if submitted:
            if not new_title.strip():
                st.warning("请输入菜名")
            else:
                image_path = save_uploaded_image(new_image)
                new_id = add_recipe(
                    title=new_title.strip(),
                    image_path=image_path,
                    ingredients=new_ingredients,
                    steps=new_steps,
                    notes=new_notes,
                )
                st.session_state.selected_recipe_id = new_id
                st.success("菜谱已保存")
                st.rerun()


# ---------- 搜索 ----------
search_keyword = render_search_bar()
recipes = list_recipes(search_keyword)


# ---------- 菜谱目录 ----------
selected_recipe_id = render_recipe_gallery(recipes)
if selected_recipe_id is not None:
    st.session_state.selected_recipe_id = selected_recipe_id
    st.rerun()


# ---------- 书本式详情页 ----------
current_recipe_id = st.session_state.get("selected_recipe_id")
if current_recipe_id:
    recipe = get_recipe(current_recipe_id)
    action = render_recipe_view(recipe)

    if action["closed"] or action["deleted"]:
        st.session_state.selected_recipe_id = None
        st.rerun()

    if action["updated"]:
        st.rerun()
