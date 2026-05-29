#  Resume Analyzer

AI-powered система анализа резюме и подбора кандидатов на вакансии.

## Описание

Resume Analyzer — это инструмент для HR специалистов который позволяет:
- Загружать фото/скан резюме (до 10 файлов одновременно)
- Автоматически извлекать навыки из резюме
- Оценивать совместимость кандидата с вакансией
- Предсказывать рыночную зарплату кандидата
- Ранжировать кандидатов по релевантности

## Архитектура
```
Фото резюме
↓
CV Pipeline (CLIP + OpenCV + EasyOCR)
↓
NLP Pipeline (sentence-transformers)
↓
ML Pipeline (GradientBoosting)
↓
Streamlit Dashboard
```

## Технологии

| Компонент | Технологии |
|---|---|
| CV | CLIP, OpenCV, EasyOCR |
| NLP | sentence-transformers, scikit-learn |
| ML | GradientBoostingRegressor |
| UI | Streamlit |

## Данные

- **Резюме:** hh.ru датасет (44 744 резюме, 20 692 IT резюме)
- **Вакансии:** hh.ru IT вакансии (48 564 вакансии)

## Установка

```bash
git clone https://github.com/your_username/resume-analyzer
cd resume-analyzer
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Запуск

```bash
streamlit run ui/streamlit_app.py
```

## Структура проекта

```
Capstone/
├── data/               # Датасеты
├── models/             # Обученные модели
├── notebook/           # Jupyter notebooks (EDA, NLP, ML)
├── src/
│   ├── cv_pipeline.py  # CV компонент
│   ├── nlp_pipeline.py # NLP компонент
│   ├── ml_pipeline.py  # ML компонент
│   └── models.py       # Загрузка моделей
├── ui/
│   └── streamlit_app.py
├── config.py
└── README.md
```

## Результаты модели

- **ML (зарплата):** RMSE = 42 997 руб., R² = 0.295
- **NLP (совместимость):** semantic similarity через sentence-transformers

## Автор
Еркын Ахметжанов — AI Engineer курс, Outpeer