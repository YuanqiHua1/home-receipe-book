from __future__ import annotations

import streamlit as st


DEFAULT_PLACEHOLDER = "输入菜名，例如：红烧肉"


def render_search_bar(
    label: str = "🔍 搜索菜谱名字",
    placeholder: str = DEFAULT_PLACEHOLDER,
    key: str = "recipe_search_keyword",
) -> str:
    """渲染搜索栏并返回当前搜索关键词。"""
    keyword = st.text_input(
        label=label,
        placeholder=placeholder,
        key=key,
    )
    return keyword.strip()
