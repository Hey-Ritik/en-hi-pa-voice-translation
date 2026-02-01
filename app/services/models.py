from transformers import MarianMTModel, MarianTokenizer, AutoModelForSeq2SeqLM, AutoTokenizer
import torch

class BaseTranslator:
    def load_model(self):
        raise NotImplementedError

    def translate(self, text, src_lang, tgt_lang):
        raise NotImplementedError

class HelsinkiTranslator(BaseTranslator):
    def __init__(self, model_name):
        self.model_name = model_name
        self.tokenizer = None
        self.model = None
    
    def load_model(self):
        print(f"Loading Helsinki model: {self.model_name}...")
        self.tokenizer = MarianTokenizer.from_pretrained(self.model_name)
        self.model = MarianMTModel.from_pretrained(self.model_name)
        print(f"Loaded {self.model_name}")

    def translate(self, text, src_lang=None, tgt_lang=None):
        # Helsinki models are one-way (e.g. en-hi), so src/tgt are implicit in the model usually
        # But we need consistent interface
        batch = self.tokenizer([text], return_tensors="pt", padding=True)
        gen = self.model.generate(**batch)
        return self.tokenizer.batch_decode(gen, skip_special_tokens=True)[0]

class NLLBTranslator(BaseTranslator):
    def __init__(self):
        self.model_name = "facebook/nllb-200-distilled-600M"
        self.tokenizer = None
        self.model = None
        # NLLB uses BCP-47 style codes + script.
        # pan_Guru = Punjabi (Gurmukhi)
        # eng_Latn = English
        # hin_Deva = Hindi
        self.lang_map = {
            'en': 'eng_Latn',
            'hi': 'hin_Deva',
            'pa': 'pan_Guru'
        }

    def load_model(self):
        print(f"Loading NLLB model: {self.model_name}...")
        self.tokenizer = AutoTokenizer.from_pretrained(self.model_name)
        self.model = AutoModelForSeq2SeqLM.from_pretrained(self.model_name)
        print(f"Loaded {self.model_name}")

    def translate(self, text, src_lang, tgt_lang):
        src_code = self.lang_map.get(src_lang)
        tgt_code = self.lang_map.get(tgt_lang)

        if not src_code or not tgt_code:
            raise ValueError(f"Unsupported language code in NLLB: {src_lang} -> {tgt_lang}")

        # NLLB requires forcing BOS token to target language
        self.tokenizer.src_lang = src_code
        encoded = self.tokenizer(text, return_tensors="pt")
        
        generated_tokens = self.model.generate(
            **encoded,
            forced_bos_token_id=self.tokenizer.convert_tokens_to_ids(tgt_code)
        )
        
        return self.tokenizer.batch_decode(generated_tokens, skip_special_tokens=True)[0]
