import os
import gradio as gr
from huggingface_hub import InferenceClient

HF_INFERENCE_TOKEN = os.environ.get("HF_INFERENCE_TOKEN","").strip()
HF_LLM_MODEL = os.environ.get("HF_LLM_MODEL","HuggingFaceH4/zephyr-7b-beta").strip()

_client = InferenceClient(model=HF_LLM_MODEL, token=HF_INFERENCE_TOKEN) if HF_INFERENCE_TOKEN else None

def llm_generate(prompt: str, max_new_tokens=450, temperature=0.2) -> str:
    if _client is None:
        raise gr.Error("HF_INFERENCE_TOKEN not set. Add it in Space secrets.")
    out = _client.text_generation(
        prompt,
        max_new_tokens=max_new_tokens,
        temperature=temperature,
        do_sample=temperature > 0,
        return_full_text=False,
    )
    return (out or "").strip()