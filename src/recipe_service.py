from __future__ import annotations

from datetime import datetime
from typing import Optional

from src.database import get_connection


TABLE_NAME = "recipes"


def _now_iso() -> str:
    return datetime.now().isoformat(timespec="seconds")


def add_recipe(
    title: str,
    image_path: Optional[str] = None,
    ingredients: str = "",
    steps: str = "",
    notes: str = "",
) -> int:
    """新增菜谱，并返回新记录的 id。"""
    now = _now_iso()

    with get_connection() as conn:
        cursor = conn.execute(
            f"""
            INSERT INTO {TABLE_NAME} (
                title,
                image_path,
                ingredients,
                steps,
                notes,
                created_at,
                updated_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (title.strip(), image_path, ingredients, steps, notes, now, now),
        )
        conn.commit()
        return int(cursor.lastrowid)


def get_recipe(recipe_id: int):
    """根据 id 获取单个菜谱。"""
    with get_connection() as conn:
        row = conn.execute(
            f"SELECT * FROM {TABLE_NAME} WHERE id = ?",
            (recipe_id,),
        ).fetchone()
    return row


def list_recipes(keyword: str = ""):
    """获取菜谱列表；如传入 keyword，则按菜名模糊搜索。"""
    with get_connection() as conn:
        if keyword.strip():
            rows = conn.execute(
                f"""
                SELECT * FROM {TABLE_NAME}
                WHERE title LIKE ?
                ORDER BY updated_at DESC, id DESC
                """,
                (f"%{keyword.strip()}%",),
            ).fetchall()
        else:
            rows = conn.execute(
                f"SELECT * FROM {TABLE_NAME} ORDER BY updated_at DESC, id DESC"
            ).fetchall()
    return rows


def update_recipe(
    recipe_id: int,
    title: str,
    image_path: Optional[str],
    ingredients: str,
    steps: str,
    notes: str,
) -> bool:
    """更新菜谱，成功返回 True。"""
    now = _now_iso()

    with get_connection() as conn:
        cursor = conn.execute(
            f"""
            UPDATE {TABLE_NAME}
            SET
                title = ?,
                image_path = ?,
                ingredients = ?,
                steps = ?,
                notes = ?,
                updated_at = ?
            WHERE id = ?
            """,
            (title.strip(), image_path, ingredients, steps, notes, now, recipe_id),
        )
        conn.commit()
        return cursor.rowcount > 0


def delete_recipe(recipe_id: int) -> bool:
    """删除菜谱，成功返回 True。"""
    with get_connection() as conn:
        cursor = conn.execute(
            f"DELETE FROM {TABLE_NAME} WHERE id = ?",
            (recipe_id,),
        )
        conn.commit()
        return cursor.rowcount > 0


def search_recipes_by_title(keyword: str):
    """按菜名搜索菜谱。"""
    return list_recipes(keyword=keyword)


if __name__ == "__main__":
    recipe_id = add_recipe(
        title="示例菜谱",
        ingredients="鸡蛋 2 个\n番茄 2 个",
        steps="1. 番茄切块\n2. 鸡蛋炒散\n3. 一起翻炒",
        notes="少许糖口感更好",
    )
    print(f"已新增菜谱，ID = {recipe_id}")
    print(get_recipe(recipe_id)["title"])
