import sys
import os

# Add project root to path
sys.path.append(os.getcwd())

from app.services.translator import translator

try:
    print("Testing translation...")
    text = "मेरा नाम रितिक है"
    source = "hi"
    target = "pa"
    
    print(f"Input: {text} ({source}->{target})")
    result = translator.translate(text, source, target)
    print(f"Result: {result}")

except Exception as e:
    print("CRASHED:")
    import traceback
    traceback.print_exc()
