#!/usr/bin/env python3
"""
Helper functions for LLM and benchmarking scripts.
"""

from __future__ import annotations

from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langchain_ollama import ChatOllama


def get_llm_response(
    prompt: str,
    *,
    model: str = "mistral",
    base_url: str = "http://localhost:11434",
    system_prompt: str = ("You are a helpful but terse AI assistant who gets straight to the point."),
    temperature: float = 0.0,
    num_predict: int = 100,  # Reduced default value
    stream: bool = False,
    num_ctx: int = 8192,  # context size
) -> str | AIMessage:
    """Send `system_prompt` + `prompt` to a local Ollama model via ``ChatOllama``.

    stream=True returns the ``AIMessage`` (the benchmark reads ``usage_metadata``); stream=False the stripped text.
    """
    llm = ChatOllama(
        model=model,
        base_url=base_url,
        temperature=temperature,
        num_predict=num_predict,
        num_ctx=num_ctx,
    )
    messages = [SystemMessage(content=system_prompt), HumanMessage(content=prompt)]
    if stream:
        return llm.invoke(messages)
    else:
        return llm.generate([messages]).generations[0][0].text.strip()
