import streamlit as st
from storage import load_tasks, toggle_task_status, delete_task

st.set_page_config(page_title="Менеджер завдань", page_icon="✅", layout="wide")

st.title("📋 Список завдань")
st.markdown("Керуйте своїми поточними справами. Використовуйте меню зліва для додавання нових завдань або перегляду статистики.")

tasks = load_tasks()

if not tasks:
    st.info("Список завдань порожній. Перейдіть на вкладку **Add Task**, щоб додати перше завдання.")
else:
    filter_status = st.radio(
        "Показати:",
        ["Усі", "Активні", "Виконані"],
        horizontal=True
    )

    filtered_tasks = tasks
    if filter_status == "Активні":
        filtered_tasks = [t for t in tasks if not t["completed"]]
    elif filter_status == "Виконані":
        filtered_tasks = [t for t in tasks if t["completed"]]

    st.divider()

    for task in filtered_tasks:
        col1, col2, col3, col4 = st.columns([0.08, 0.57, 0.2, 0.15])
        
        with col1:
            is_done = st.checkbox(
                "Виконано",
                value=task["completed"],
                key=f"chk_{task['id']}",
                label_visibility="collapsed"
            )
            if is_done != task["completed"]:
                toggle_task_status(task["id"])
                st.rerun()

        with col2:
            title_text = f"~~{task['title']}~~" if task["completed"] else f"**{task['title']}**"
            st.markdown(title_text)
            if task["description"]:
                st.caption(task["description"])

        with col3:
            priority_colors = {"Високий": "🔴", "Середній": "🟡", "Низький": "🟢"}
            icon = priority_colors.get(task["priority"], "⚪")
            st.write(f"{icon} {task['priority']}")
            st.caption(f"Дедлайн: {task['due_date']}")

        with col4:
            if st.button("🗑️ Видалити", key=f"del_{task['id']}"):
                delete_task(task["id"])
                st.toast("Завдання видалено!", icon="🗑️")
                st.rerun()
        
        st.divider()
