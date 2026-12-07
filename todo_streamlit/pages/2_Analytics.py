import streamlit as st
import pandas as pd
from storage import load_tasks, save_tasks

st.set_page_config(page_title="Аналітика", page_icon="📊", layout="wide")

st.title("📊 Статистика виконання завдань")

tasks = load_tasks()

if not tasks:
    st.info("Немає даних для аналізу. Додайте кілька завдань.")
else:
    total = len(tasks)
    completed = sum(1 for t in tasks if t["completed"])
    active = total - completed
    progress = completed / total if total > 0 else 0

    col1, col2, col3 = st.columns(3)
    col1.metric("Всього завдань", total)
    col2.metric("Виконано", completed)
    col3.metric("В процесі", active)

    st.subheader("Загальний прогрес")
    st.progress(progress, text=f"Виконано {int(progress * 100)}%")

    st.subheader("Таблиця всіх завдань")
    df = pd.DataFrame(tasks)[["title", "priority", "due_date", "completed"]]
    df.columns = ["Назва", "Пріоритет", "Дедлайн", "Виконано"]
    st.dataframe(df, use_container_width=True, hide_index=True)

    if completed > 0:
        if st.button("🧹 Очистити всі виконані завдання"):
            remaining = [t for t in tasks if not t["completed"]]
            save_tasks(remaining)
            st.success("Виконані завдання видалено!")
            st.rerun()
