# src/nlp_pipeline.py

from sklearn.metrics.pairwise import cosine_similarity

from src.models import nlp_model

def analyze_match(resume_skills: list, vacancy_skills: list) -> dict:
    if not resume_skills or not vacancy_skills:
        return {
            "score": 0.0,
            "matched": [],
            "missing": []
        }

    set1 = set(resume_skills)
    set2 = set(s.lower() for s in vacancy_skills)
    missing = set2 - set1

    resume_text = " ".join(resume_skills)
    vacancy_text = " ".join([s.lower() for s in vacancy_skills])
    embeddings = nlp_model.encode([resume_text, vacancy_text])
    semantic = round(float(cosine_similarity(
        [embeddings[0]], [embeddings[1]])[0][0]), 3)

    return {
        "score": semantic,
        "missing": list(missing)
    }


if __name__ == "__main__":
    result = analyze_match(
        ["python", "sql", "linux", "django"],
        ["python", "docker", "postgresql", "django"]
    )
    print(result)