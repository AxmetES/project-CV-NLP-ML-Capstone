import cv2
import re
import torch

import numpy as np
from PIL import Image
from rapidfuzz import fuzz

from src.models import clip_processor, clip_model, reader
from src.nlp_pipeline import analyze_match


LABELS = [
    "a resume document with work experience and skills",
    "a random document or paper without resume structure",
    "a photo or image without text"
]


from config import settings


def is_resume(image_path: str, threshold: float = 0.5) -> dict:
    """
    CLIP определяет является ли документ резюме
    """
    image = Image.open(image_path)

    inputs = clip_processor(
        text=LABELS,
        images=image,
        return_tensors="pt",
        padding=True
    )

    with torch.no_grad():
        outputs = clip_model(**inputs)
        probs = outputs.logits_per_image.softmax(dim=1)

    resume_prob = probs[0][0].item()

    return {
        "is_resume": resume_prob > threshold,
        "confidence": round(resume_prob, 3),
        "label": LABELS[probs.argmax().item()]
    }


def preprocess_image(image_path: str) -> np.ndarray:
    """
    OpenCV улучшает качество фото резюме перед OCR:
    - конвертируем в grayscale
    - убираем шум
    - увеличиваем контраст
    """
    img = cv2.imread(image_path)
    img = cv2.resize(img, None, fx=3, fy=3, interpolation=cv2.INTER_CUBIC)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    denoised = cv2.fastNlMeansDenoising(gray, h=10)
    return denoised


def extract_skills_from_text(text: str) -> list:
    text_lower = text.lower()
    found = []

    # Разбиваем текст на слова
    words = text_lower.split()

    for skill in settings.SKILLS_DICT:
        # Точное совпадение
        if skill in text_lower:
            found.append(skill)
            continue

        # Нечёткое совпадение для каждого слова
        for word in words:
            if fuzz.ratio(skill, word) > 85:  # 85% схожесть
                found.append(skill)
                break

    return list(dict.fromkeys(found))


def extract_text(image_path: str) -> str:
    results = reader.readtext(image_path)
    text = " ".join([res[1] for res in results])
    return text


def process_resume(image_path: str, vacancy_skills: list) -> dict:

    # Шаг 1 — CLIP проверяет что это резюме
    clip_result = is_resume(image_path)
    if not clip_result["is_resume"]:
        return {"error": "Это не резюме"}

    # Шаг 2 — OpenCV предобработка
    img_processed = preprocess_image(image_path)
    cv2.imwrite("processed_temp.png", img_processed)

    # Шаг 3 — EasyOCR извлекает текст
    text = extract_text("processed_temp.png")

    # Шаг 4 — извлекаем навыки из резюме
    resume_skills = extract_skills_from_text(text)

    # Шаг 5 — сравниваем с вакансией
    match = analyze_match(resume_skills, vacancy_skills)

    return {
        "is_resume": True,
        "resume_skills": resume_skills,
        "vacancy_skills": vacancy_skills,
        "score": f'{match["score"] * 100:.1f}%',
        "missing": match["missing"]
    }

if __name__ == "__main__":
    # vacancy_skills = ["javascript", "react", "css", "git", "docker"]
    # vacancy_skills = ["Python", "Flask", "Django", "FastAPI", "SQL", "PostgreSQL", "NoSQL", "RabbitMQ"]
    # vacancy_skills = ["1c", "SQL", "PostgreSQL", "NoSQL", "Linux"]
    vacancy_skills = ["C++", "Php", "Java", "Javascript", "Python"]

    result = process_resume(
        # str(f"{settings.FILES_DIR}/resume_2.png"),
        str(f"{settings.FILES_DIR}/resume_5.png"),
        vacancy_skills
    )

    print(f"score: {result['score']}")
    print(f"missing: {result['missing']}")
