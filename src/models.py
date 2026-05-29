# src/models.py — загружаем все модели один раз
from sentence_transformers import SentenceTransformer
from transformers import CLIPModel, CLIPProcessor
import easyocr

print("Загружаем модели...")

nlp_model = SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")
clip_model = CLIPModel.from_pretrained("openai/clip-vit-base-patch32")
clip_processor = CLIPProcessor.from_pretrained("openai/clip-vit-base-patch32")
reader = easyocr.Reader(["ru", "en"])


print("Модели загружены!")