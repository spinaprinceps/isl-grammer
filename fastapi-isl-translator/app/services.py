import os
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
import torch
import spacy

# Load spaCy English model
nlp = spacy.load("en_core_web_sm")

# Hugging Face repo id
HF_MODEL_ID = os.getenv("HF_MODEL_ID", "spinaprinceps/isl-grammer-transformer")

# Load tokenizer and model
tokenizer = AutoTokenizer.from_pretrained(HF_MODEL_ID)
model = AutoModelForSeq2SeqLM.from_pretrained(HF_MODEL_ID)

if torch.cuda.is_available():
    model = model.to("cuda")

def raw_translate(text: str) -> str:
    inputs = tokenizer(text, return_tensors="pt", truncation=True)
    if torch.cuda.is_available():
        inputs = {k: v.to("cuda") for k, v in inputs.items()}
    outputs = model.generate(**inputs, max_length=64, num_beams=4)
    return tokenizer.decode(outputs[0], skip_special_tokens=True)

def isl_postprocess(text: str) -> str:
    """
    Apply ISL grammar rules: remove auxiliaries, convert verb to base,
    and reorder to Subject-Object-Verb.
    """
    doc = nlp(text)

    subject = None
    verb = None
    objects = []

    for token in doc:
        if token.dep_ in ("nsubj", "nsubjpass"):
            subject = token.text
        elif token.pos_ == "VERB":
            verb = token.lemma_  # base form
        elif token.dep_ in ("dobj", "pobj"):
            objects.append(token.text)

    # Build SOV: Subject Object Verb
    parts = [subject] + objects + [verb]
    isl_sentence = " ".join([p for p in parts if p])

    return isl_sentence.strip()

def translate(text: str) -> str:
    raw = raw_translate(text)
    return isl_postprocess(raw)
