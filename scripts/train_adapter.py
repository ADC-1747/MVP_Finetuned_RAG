import torch
from datasets import Dataset
from transformers import AutoTokenizer, AutoModelForCausalLM, Trainer, TrainingArguments
from peft import LoraConfig, get_peft_model  # , prepare_model_for_int8_training
import json

# Load dataset from file
with open("datasets/dataset.json", "r") as f:
    raw_data = json.load(f)

# 1. Prepare toy QA dataset
data = [
    {"question": x['question'], "answer": x['answer']} for x in raw_data[0:5]
]

# Convert to HuggingFace Dataset
dataset = Dataset.from_list(data)

# Tokenizer setup
model_name = "distilgpt2"
tokenizer = AutoTokenizer.from_pretrained(model_name)
tokenizer.pad_token = tokenizer.eos_token  # GPT2 needs pad token

# Tokenize function with labels for loss computation
def tokenize_function(example):
    # Concatenate question + answer as input
    prompt = f"Q: {example['question']}\nA: {example['answer']}"
    tokenized = tokenizer(prompt, truncation=True, padding="max_length", max_length=128) # 64
    # Add labels for causal LM training
    tokenized["labels"] = tokenized["input_ids"].copy()
    return tokenized

tokenized_dataset = dataset.map(tokenize_function, batched=False)

# Convert to torch format including labels
tokenized_dataset.set_format(type="torch", columns=["input_ids", "attention_mask", "labels"])

# 2. Load base model
model = AutoModelForCausalLM.from_pretrained(model_name)

# 3. Prepare LoRA configuration
lora_config = LoraConfig(
    r=4,               # rank
    lora_alpha=16,
    target_modules=["c_attn"],  # GPT2 attention layers
    lora_dropout=0.1,
    bias="none",
    task_type="CAUSAL_LM"
)

# Wrap model with LoRA
model = get_peft_model(model, lora_config)

# 4. Training setup
training_args = TrainingArguments(
    output_dir="trained_adapter/checkpoints",
    per_device_train_batch_size=1,
    num_train_epochs=50,
    learning_rate=1e-4,
    logging_steps=1,
    save_total_limit=1,
    save_strategy="epoch",
    fp16=False,  # CPU-friendly
)

# Trainer
trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=tokenized_dataset,
)

# 5. Train
trainer.train()

# 6. Save LoRA adapter
model.save_pretrained("trained_adapter/adapter")

