from transformers import MBart50TokenizerFast

model_name = "facebook/mbart-large-50-many-to-many-mmt"
tokenizer = MBart50TokenizerFast.from_pretrained(model_name)

print("Available keys in lang_code_to_id:")
for key in tokenizer.lang_code_to_id.keys():
    if 'pa' in key or 'IN' in key:
        print(key)
