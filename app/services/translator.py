from app.services.models import HelsinkiTranslator, NLLBTranslator
from app.utils.text_utils import normalize_text

class ModelRouter:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(ModelRouter, cls).__new__(cls)
            cls._instance.models = {}
            cls._instance.load_models()
        return cls._instance

    def load_models(self):
        # Initialize models lazily or on startup
        pass

    def get_model(self, model_key):
        if model_key not in self.models:
            if model_key == 'en-hi':
                self.models[model_key] = HelsinkiTranslator('Helsinki-NLP/opus-mt-en-hi')
                self.models[model_key].load_model()
            elif model_key == 'hi-en':
                self.models[model_key] = HelsinkiTranslator('Helsinki-NLP/opus-mt-hi-en')
                self.models[model_key].load_model()
            elif model_key == 'nllb':
                self.models[model_key] = NLLBTranslator()
                self.models[model_key].load_model()
        return self.models[model_key]

    def translate(self, text, source_lang, target_lang):
        # 0. Normalize Input
        text = normalize_text(text, source_lang)
        
        # Routing Logic
        
        # --- Direct Pairs ---
        
        # 1. English <-> Hindi (Use Helsinki)
        if source_lang == 'en' and target_lang == 'hi':
            return self.get_model('en-hi').translate(text)
        
        if source_lang == 'hi' and target_lang == 'en':
            return self.get_model('hi-en').translate(text)
            
        # 2. English <-> Punjabi (Use NLLB)
        if (source_lang == 'en' and target_lang == 'pa') or (source_lang == 'pa' and target_lang == 'en'):
             return self.get_model('nllb').translate(text, source_lang, target_lang)

        # --- Pivot Pairs (Hi <-> Pa) ---
        
        # 3. Hindi -> Punjabi (Hi -> En -> Pa)
        if source_lang == 'hi' and target_lang == 'pa':
            print("Pivoting: Hi -> En -> Pa")
            intermediate = self.get_model('hi-en').translate(text)
            print(f"Intermediate (En): {intermediate}")
            final = self.get_model('nllb').translate(intermediate, 'en', 'pa')
            return final

        # 4. Punjabi -> Hindi (Pa -> En -> Hi)
        if source_lang == 'pa' and target_lang == 'hi':
            print("Pivoting: Pa -> En -> Hi")
            intermediate = self.get_model('nllb').translate(text, 'pa', 'en')
            print(f"Intermediate (En): {intermediate}")
            final = self.get_model('en-hi').translate(intermediate)
            return final

        # Fallback
        print(f"Fallback direct translation for {source_lang}->{target_lang}")
        return self.get_model('nllb').translate(text, source_lang, target_lang)

# Global router instance
translator = ModelRouter()
