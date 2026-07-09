from langchain_community.document_loaders import PyPDFLoader

loader=PyPDFLoader("Explainx.ai_RAG.pdf")
documents=loader.load()

print(f"loaded {len(documents)} pages")

import re

def clean(text):
    text = re.sub(r'\s+', ' ',text)
    text = re.sub(r'Page \d+','', text)
    text = re.sub(r'[^\w\s\.,\!\?]','',text)

    return text.strip()

for doc in documents:
    doc.page_content = clean(dock.page_content)

from presidio_analyzer import AnalyzerEngine
from presidio_anonymizer import AnonymizerEngine

analyzer = AnalyzerEngine()
anonymizer =  AnonymizerEngine()

def mask_pii(text):
    results = analyzer.analyze(text=text, )