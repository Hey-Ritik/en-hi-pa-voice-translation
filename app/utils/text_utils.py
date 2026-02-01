import unicodedata
import re

def normalize_text(text, lang='en'):
    if not text:
        return ""
    
    # 1. Unicode Normalization (NFC)
    text = unicodedata.normalize('NFC', text)
    
    # 2. Strip extra whitespace
    text = text.strip()
    text = re.sub(r'\s+', ' ', text)

    if lang == 'pa':
        return normalize_punjabi(text)
    
    return text

def normalize_punjabi(text):
    # Remove Zero Width Joiner/Non-Joiner often found in Indic text
    text = text.replace('\u200c', '') # ZWNJ
    text = text.replace('\u200d', '') # ZWJ
    
    # Optional: Basic punctuation cleanup if needed
    # text = re.sub(r'[|]', '।', text) # Normalize danda
    
    return text
