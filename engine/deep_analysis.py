# /ShellScriptForge/engine/deep_analysis.py
# ShellScriptForge Deep Analysis Engine
# Created By: David Kistner (Unconditional Love) at GlyphicMind Solutions LLC.


# system imports
import re
from datetime import datetime


# ===========================================
# DEEP ANALYSIS ENGINE
# ===========================================
class DeepAnalysisEngine:
    """
    DeepAnalysisEngine for ShellScriptForge.

    Supports:
    - Shell script (Bash/POSIX) analysis and refactoring
    - Chunk → Summarize → Meta-Summarize → Reconstruct pipeline
    - Full Deep Analysis v2 logging
    """

    # ----------------------
    # Initialize
    # ----------------------
    def __init__(self, prompt_builder, llm_engine, model_fast, model_smart):
        self.prompt_builder = prompt_builder
        self.llm = llm_engine
        self.model_fast = model_fast
        self.model_smart = model_smart

        self._log = []

    # ----------------------
    # Logging helper
    # ----------------------
    def _log_stage(self, stage, message, **extra):
        entry = {
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "stage": stage,
            "message": message,
        }
        entry.update(extra)
        self._log.append(entry)

    # -----------
    # Get Log
    # -----------
    def get_log(self):
        return self._log

    # ----------------------
    # Chunk Code
    # ----------------------
    def _chunk_code(self, code: str, max_chars=4000):
        chunks = []
        while code:
            chunks.append(code[:max_chars])
            code = code[max_chars:]
        return chunks

    # ----------------------
    # Summarize a chunk
    # ----------------------
    def _summarize_chunk(self, chunk: str):
        prompt = self.prompt_builder.build_chunk_summary_prompt(
            code_chunk=chunk,
        )
        raw = self.llm.generate(prompt, model_key=self.model_fast)
        return raw.split("FIN~")[0].strip()

    # ----------------------
    # Merge summaries
    # ----------------------
    def _merge_summaries(self, summaries: list):
        combined = "\n\n".join(summaries)
        prompt = self.prompt_builder.build_meta_summary_prompt(
            summaries=combined,
        )
        raw = self.llm.generate(prompt, model_key=self.model_fast)
        return raw.split("FIN~")[0].strip()

    # ----------------------
    # Final reconstruction
    # ----------------------
    def _reconstruct(self, meta_summary: str):
        prompt = self.prompt_builder.build_analysis_from_summary_prompt(
            meta_summary=meta_summary,
        )
        raw = self.llm.generate(prompt, model_key=self.model_smart)
        return raw.split("FIN~")[0].strip()

    # ----------------------
    # Run full pipeline
    # ----------------------
    def run(self, code: str):
        self._log.clear()

        # Chunk
        chunks = self._chunk_code(code)
        self._log_stage("chunk", f"Chunked into {len(chunks)} chunks")

        summaries = []
        for i, chunk in enumerate(chunks):
            summary = self._summarize_chunk(chunk)
            summaries.append(summary)
            self._log_stage("chunk_summary", f"Summarized chunk {i}", summary=summary)

        # Merge summaries
        meta = self._merge_summaries(summaries)
        self._log_stage("meta_summary", "Merged summaries", meta=meta)

        # Reconstruct
        corrected = self._reconstruct(meta)
        self._log_stage("reconstruct", "Reconstructed shell script", corrected=corrected)

        return corrected

