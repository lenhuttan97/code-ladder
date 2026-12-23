# module: solutions for the exercises


def lora_parameters(in_features, out_features, rank):
    """Trainable numbers that LoRA adds to one Linear layer."""
    return rank * in_features + out_features * rank


def adapter_megabytes(layers, in_features, out_features, rank, bytes_per_number=2):
    return layers * lora_parameters(in_features, out_features, rank) * bytes_per_number / 1e6


def next_step(needs_private_or_fresh_facts, prompt_with_examples_passes_eval, has_hundreds_of_examples):
    """What to try next for a task that has an evaluation set."""
    if needs_private_or_fresh_facts:
        return "rag"
    if prompt_with_examples_passes_eval:
        return "prompt"
    return "fine-tune" if has_hundreds_of_examples else "collect examples"
