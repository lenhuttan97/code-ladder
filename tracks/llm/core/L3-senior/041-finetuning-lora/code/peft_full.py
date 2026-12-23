"""LoRA on a real model with PEFT. NOT RUN for this lesson: it downloads a model and wants a GPU.

pip install torch transformers==5.27.1 peft==0.22.0
python peft_full.py train.jsonl       # one {"prompt": ..., "answer": ...} per line
"""
import json
import sys

import torch
from peft import LoraConfig, TaskType, get_peft_model
from transformers import AutoModelForCausalLM, AutoTokenizer

MODEL = "Qwen/Qwen3-0.6B"


def main(path):
    tokenizer = AutoTokenizer.from_pretrained(MODEL)
    model = AutoModelForCausalLM.from_pretrained(MODEL, dtype="auto", device_map="auto")
    config = LoraConfig(
        task_type=TaskType.CAUSAL_LM, r=8, lora_alpha=16, lora_dropout=0.05,
        target_modules=["q_proj", "k_proj", "v_proj", "o_proj"],
    )
    model = get_peft_model(model, config)
    model.print_trainable_parameters()

    with open(path, encoding="utf-8") as lines:
        examples = [json.loads(line) for line in lines]
    optimizer = torch.optim.AdamW([p for p in model.parameters() if p.requires_grad], lr=2e-4)
    model.train()
    for epoch in range(3):
        for example in examples:  # batch of 1 keeps the script short
            messages = [{"role": "user", "content": example["prompt"]}, {"role": "assistant", "content": example["answer"]}]
            ids = tokenizer.apply_chat_template(messages, return_tensors="pt", return_dict=True).to(model.device)
            loss = model(**ids, labels=ids["input_ids"]).loss
            optimizer.zero_grad()
            loss.backward()
            optimizer.step()
        print(f"epoch {epoch}: last loss {loss.item():.3f}")
    model.save_pretrained("adapter")  # only the LoRA weights


if __name__ == "__main__":
    main(sys.argv[1])
