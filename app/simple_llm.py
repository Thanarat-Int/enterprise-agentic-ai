from typing import Optional, List

class SimpleLLM:
    """
    Deterministic LLM Wrapper
    - No hallucination
    - Enterprise-friendly
    - Swappable with real LLM later
    """

    def answer(
        self,
        question: str,
        evidence: Optional[str] = None,
        tool_result: Optional[str] = None,
        citations: Optional[List[str]] = None,
    ) -> str:
        lines = []

        # 1) Header
        lines.append("Answer:")

        # 2) Core logic (very explicit)
        if evidence:
            lines.append("Based on internal knowledge base:")
            lines.append(evidence)
        elif tool_result:
            lines.append("Based on system data:")
            lines.append(tool_result)
        else:
            lines.append(
                "Not found in internal knowledge base. "
                "Please provide more details or clarify the request."
            )

        # 3) Citations
        if citations:
            lines.append("\nCitations:")
            for c in citations:
                lines.append(f"- {c}")

        return "\n".join(lines)
