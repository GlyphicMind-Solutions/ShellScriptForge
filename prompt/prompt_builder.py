# /ShellScriptForge/prompt/prompt_builder.py
# ShellScriptForge Prompt Builder (model-family aware)
# Created By: David Kistner (Unconditional Love) at GlyphicMind Solutions LLC.



# system imports
import re



# ==========================================
# PROMPT BUILDER CLASS
# ==========================================
class PromptBuilder:
    """
    PromptBuilder
        - Builds model-family-aware prompts for ShellScriptForge.
        - Output: shell script ONLY. No markdown. End with FIN~.
        - Supports multi-file output using '# FILE:' markers.
    """

    # -------------------------
    # Build Prompt
    # -------------------------
    def build_prompt(self, topic: str, model_key: str) -> str:
        family = self._infer_family(model_key)

        if family == "gpt":
            return self._build_gpt_prompt(topic)
        if family == "mistral":
            return self._build_mistral_prompt(topic)
        if family == "qwen":
            return self._build_qwen_prompt(topic)
        if family == "deepseek":
            return self._build_deepseek_prompt(topic)
        if family == "phi":
            return self._build_phi_prompt(topic)

        # default → llama-style
        return self._build_llama_prompt(topic)

    # -------------------------
    # Infer Family
    # -------------------------
    def _infer_family(self, model_key: str) -> str:
        k = model_key.lower()

        if "gpt" in k:
            return "gpt"
        if "mistral" in k:
            return "mistral"
        if "qwen" in k:
            return "qwen"
        if "deepseek" in k:
            return "deepseek"
        if "phi" in k:
            return "phi"
        if "llama" in k or "hermes" in k:
            return "llama"

        return "llama"

# ==========================================
# TEMPLATE SECTION
# ==========================================

    # -------------------------
    # GPT template
    # -------------------------
    def _build_gpt_prompt(self, topic: str) -> str:
        return (
            "<|start|>system<|message|>\n"
            "\"You are an Agent using ShellScriptForge.\"\n"
            "\"Rules:\"\n"
            "\"1. All reasoning stays inside assistant analysis channel.\"\n"
            "\"2. Final output is pure shell script in assistant final channel.\"\n"
            "\"3. Use '# FILE: filename.sh' markers for multi-file shell output.\"\n"
            "\"4. No markdown, no commentary, no backticks.\"\n"
            "\"5. Generate shell script ONLY (Bash/POSIX).\"\n"
            "\"6. When you are complete end with FIN~.\"\n"
            "<|end|>\n\n"
            "<|start|>user<|message|>\n"
            f"{topic}\n"
            "<|end|>\n\n"
            "<|start|>assistant<|channel|>analysis<|message|>\n"
            "...\n"
            "<|end|>\n\n"
            "<|start|>assistant<|channel|>final<|message|>\n"
        )

    # -------------------------
    # Mistral template
    # -------------------------
    def _build_mistral_prompt(self, topic: str) -> str:
        return (
            "<|im_start|>system\n"
            "[INST]\n"
            "\"You are an Agent using ShellScriptForge.\"\n"
            "\"Rules:\"\n"
            "\"1. Use '# FILE: filename.sh' markers for multi-file shell output.\"\n"
            "\"2. No markdown, no commentary, no backticks.\"\n"
            "\"3. Generate shell script ONLY (Bash/POSIX).\"\n"
            "\"4. When you are complete end with FIN~.\"\n"
            "[/INST]\n"
            "<|im_end|>\n\n"
            "<|im_start|>user\n"
            f"{topic}\n"
            "<|im_end|>\n\n"
            "<|im_start|>assistant\n"
        )

    # -------------------------
    # Qwen template
    # -------------------------
    def _build_qwen_prompt(self, topic: str) -> str:
        return (
            "<|im_start|>system\n"
            "\"You are an Agent using ShellScriptForge.\"\n"
            "\"Rules:\"\n"
            "\"1. Use '# FILE: filename.sh' markers for multi-file shell output.\"\n"
            "\"2. No markdown, no commentary, no backticks.\"\n"
            "\"3. Generate shell script ONLY (Bash/POSIX).\"\n"
            "\"4. When you are complete end with FIN~.\"\n"
            "<|im_end|>\n\n"
            "<|im_start|>user\n"
            f"{topic}\n"
            "<|im_end|>\n\n"
            "<|im_start|>assistant\n"
        )

    # -------------------------
    # DeepSeek template
    # -------------------------
    def _build_deepseek_prompt(self, topic: str) -> str:
        return (
            "<|begin_of_text|><|system|>\n"
            "\"You are an Agent using ShellScriptForge.\"\n"
            "\"Rules:\"\n"
            "\"1. Use '# FILE: filename.sh' markers for multi-file shell output.\"\n"
            "\"2. No markdown, no commentary, no backticks.\"\n"
            "\"3. Generate shell script ONLY (Bash/POSIX).\"\n"
            "\"4. When you are complete end with FIN~.\"\n"
            "<|end|>\n\n"
            "<|user|>\n"
            f"{topic}\n"
            "<|end|>\n\n"
            "<|assistant|>\n"
        )

    # -------------------------
    # Phi template
    # -------------------------
    def _build_phi_prompt(self, topic: str) -> str:
        return (
            "### System\n"
            "\"You are an Agent using ShellScriptForge.\"\n"
            "\"Rules:\"\n"
            "\"1. Use '# FILE: filename.sh' markers for multi-file shell output.\"\n"
            "\"2. No markdown, no commentary, no backticks.\"\n"
            "\"3. Generate shell script ONLY (Bash/POSIX).\"\n"
            "\"4. When you are complete end with FIN~.\"\n"
            "### User\n"
            f"{topic}\n\n"
            "### Assistant\n"
        )

    # -------------------------
    # Llama / default template
    # -------------------------
    def _build_llama_prompt(self, topic: str) -> str:
        return (
            "<|im_start|>system\n"
            "\"You are an Agent using ShellScriptForge.\"\n"
            "\"Rules:\"\n"
            "\"1. Use '# FILE: filename.sh' markers for multi-file shell output.\"\n"
            "\"2. No markdown, no commentary, no backticks.\"\n"
            "\"3. Generate shell script ONLY (Bash/POSIX).\"\n"
            "\"4. When you are complete end with FIN~.\"\n"
            "<|im_end|>\n\n"
            "<|im_start|>user\n"
            f"{topic}\n"
            "<|im_end|>\n\n"
            "<|im_start|>assistant\n"
        )

# ==========================================
# DEEP ANALYSIS PROMPTS
# ==========================================
    # -------------------------
    # Chunk Summary Prompt
    # -------------------------
    def build_chunk_summary_prompt(self, code_chunk: str) -> str:
        return (
            "Summarize the following shell script chunk.\n"
            "Focus on commands, functions, environment variables, control flow, and side effects.\n"
            "Do NOT output code. Provide a structured summary only.\n"
            "End with FIN~.\n\n"
            f"{code_chunk}\n\nFIN~"
        )

    # -------------------------
    # Meta Summary Prompt
    # -------------------------
    def build_meta_summary_prompt(self, summaries: str) -> str:
        return (
            "Merge the following shell script summaries into a single meta-summary.\n"
            "Do NOT output code. Provide a unified summary.\n"
            "End with FIN~.\n\n"
            f"{summaries}\n\nFIN~"
        )

    # -------------------------
    # Reconstruction Prompt
    # -------------------------
    def build_analysis_from_summary_prompt(self, meta_summary: str) -> str:
        return (
            "Reconstruct shell script code from the following meta-summary.\n"
            "Rules:\n"
            "- Output shell script ONLY (Bash/POSIX).\n"
            "- No markdown, no commentary.\n"
            "- Use '# FILE: filename.sh' markers for multi-file output when appropriate.\n"
            "- Use safe quoting and clear function structure.\n"
            "- End with FIN~.\n\n"
            f"{meta_summary}\n\nFIN~"
        )

