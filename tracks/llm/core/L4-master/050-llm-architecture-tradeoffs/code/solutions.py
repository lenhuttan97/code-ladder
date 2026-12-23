# module: solutions for the exercises
from costs import monthly
from retrieval import rank


def missed(questions, sections, k):
    """The questions whose section is not in the top k, with what came first."""
    return [(q, rank(q, sections)[0]) for q, gold in questions if gold not in rank(q, sections)[:k]]


def cache_saving(requests, document_tokens, question_tokens, output_tokens):
    """USD saved per month by caching the document. 0 when it is too short to cache."""
    total = document_tokens + question_tokens
    return monthly(requests, total, output_tokens) - monthly(requests, total, output_tokens, document_tokens)


def choose(*, code_passes, prompt_passes, needs_documents, needs_actions, steps_known):
    """The simplest design that fits, given what the evaluation said."""
    if code_passes:
        return "code"
    if needs_actions:
        return "workflow" if steps_known else "agent"
    if needs_documents:
        return "rag"
    return "prompt" if prompt_passes else "fine-tune"
