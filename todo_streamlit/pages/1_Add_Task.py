import streamlit as st
from datetime import date
from storage import add_task, load_tasks

st.set_page_config(page_title="Додати завдання", page_icon="➕")

st.title("➕ Додати нове завдання")

with st.form("add_task_form", clear_on_submit=True):
    title = st.text_input("Назва завдання *", placeholder="Наприклад: Здати лабораторну роботу")
    description = st.text_area("Опис (необов'язково)", placeholder="Деталі виконання...")
    
    col1, col2 = st.columns(2)
    with col1:
        priority = st.selectbox("Пріоритет", ["Високий", "Середній", "Низький"], index=1)
    with col2:
        due_date = st.date_input("Дата виконання", min_value=date.today())

    submitted = st.form_submit_button("Зберегти завдання", type="primary")

    if submitted:
        clean_title = title.strip()
        existing_titles = [t["title"].lower() for t in load_tasks() if not t["completed"]]

        if not clean_title:
            st.error("❌ Помилка: Назва завдання не може бути порожньою або складатися лише з пробілів.")
        elif len(clean_title) < 3:
            st.warning("⚠️ Назва занадто коротка. Введіть щонайменше 3 символи.")
        elif clean_title.lower() in existing_titles:
            st.warning("⚠️ Таке активне завдання вже існує у списку!")
        else:
            add_task(clean_title, description, priority, due_date)
            st.success(f"✅ Завдання **'{clean_title}'** успішно додано!")
