import os
import sys
import tempfile
import time

import pandas as pd
import streamlit as st

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.cv_pipeline import process_resume
from src.ml_pipeline import predict_salary

icons = ["🧠"]
icon = icons[int(time.time()) % len(icons)]
st.set_page_config(
    page_title="Resume Analyzer",
    page_icon=icon,
    layout="wide"
)

st.title("📄 Resume Analyzer")
st.subheader("Анализ резюме и подбор вакансий")

col1, col2 = st.columns(2)

with col1:
    st.header("1. Загрузи резюме")
    uploaded_files = st.file_uploader(
        "Фото или скан резюме (до 10 файлов)",
        type=["png", "jpg", "jpeg"],
        accept_multiple_files=True
    )

with col2:
    st.header("2. Введи навыки вакансии")
    vacancy_input = st.text_area(
        "Навыки через запятую",
        placeholder="python, django, docker, git, postgresql",
        height=150
    )

if st.button("🔍 Анализировать", use_container_width=True):
    if not uploaded_files:
        st.error("Загрузи хотя бы одно резюме!")
    elif not vacancy_input:
        st.error("Введи навыки вакансии!")
    else:
        vacancy_skills = [
            s.strip().strip('"').strip("'")
            for s in vacancy_input.split(",")
        ]
        results = []

        for uploaded_file in uploaded_files:
            with st.spinner(f"Анализируем {uploaded_file.name}..."):
                with tempfile.NamedTemporaryFile(
                    delete=False, suffix=".png"
                ) as tmp:
                    tmp.write(uploaded_file.getvalue())
                    tmp_path = tmp.name

                result = process_resume(tmp_path, vacancy_skills)
                salary = predict_salary(result.get("resume_skills", []))

                results.append({
                    "Файл": uploaded_file.name,
                    "Навыки": ", ".join(result.get("resume_skills", [])),
                    "Совместимость": result.get("score", "0%"),
                    "Зарплата": f"{salary:,} руб.",
                    "Не хватает": ", ".join(result.get("missing", []))
                })

        st.divider()
        st.header("📊 Результаты")
        df_results = pd.DataFrame(results)

        # Сортируем по совместимости
        df_results["Совместимость_num"] = df_results["Совместимость"].str.replace("%", "").astype(float)
        df_results = df_results.sort_values(
            "Совместимость_num",
            ascending=False).drop(columns=["Совместимость_num"])
        df_results = df_results.reset_index(drop=True)

        st.dataframe(df_results, use_container_width=True)