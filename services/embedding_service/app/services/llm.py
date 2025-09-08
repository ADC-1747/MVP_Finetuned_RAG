from transformers import AutoModelForCausalLM, AutoTokenizer
import torch
from peft import PeftModel


# Load the model once at startup
MODEL_NAME = "distilgpt2"
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
base_model = AutoModelForCausalLM.from_pretrained(MODEL_NAME)
model = PeftModel.from_pretrained(base_model, "trained_adapter/adapter")


# Fix for attention mask warning
tokenizer.pad_token = tokenizer.eos_token

def generate_answer(prompt: str, max_tokens: int = 100) -> str:
    """
    Generate a text continuation given a prompt using DistilGPT-2.
    
    Args:
        prompt (str): The input prompt text.
        max_tokens (int): Maximum number of tokens to generate.

    Returns:
        str: The generated answer text.
    """
    # Tokenize with attention mask
    inputs = tokenizer(
        prompt,
        return_tensors="pt",
        padding=True,
        truncation=True
    )
    
    outputs = model.generate(
        **inputs,
        max_length=inputs['input_ids'].shape[1] + max_tokens,
        do_sample=True,
        top_p=0.95,
        top_k=50,
        eos_token_id=tokenizer.eos_token_id,
        temperature=0.1
    )
    
    text = tokenizer.decode(outputs[0], skip_special_tokens=True)
    # Return only the generated part
    answer = text[len(prompt):].strip()
    return answer
