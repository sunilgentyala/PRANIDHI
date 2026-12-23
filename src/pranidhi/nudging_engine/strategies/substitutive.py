"""
Substitutive Reformulation: replaces sensitive data with synthetic equivalents.
"""

from typing import ClassVar

from pranidhi.models import (
    CoachingStrategy,
    CoachingSuggestion,
    RiskAnnotation,
    UserContext,
)


class SubstitutiveReformulator:

    PLACEHOLDERS: ClassVar[dict[str, str]] = {
        "PII_FRAGMENT": "[REDACTED-PII]",
        "CREDENTIAL": "[REDACTED-CREDENTIAL]",
        "CODE_SNIPPET": "[code snippet describing the logic without proprietary details]",
        "URL": "[internal-url-redacted]",
        "TABULAR_DATA": "[sample data with synthetic values]",
    }

    def suggest(self, annotation: RiskAnnotation, original_prompt: str, user_context: UserContext) -> CoachingSuggestion:
        sensitive = annotation.block.content
        bt = annotation.block.block_type.value
        replacement = self.PLACEHOLDERS.get(bt, "[REDACTED]")
        safe_prompt = original_prompt.replace(sensitive, replacement)

        return CoachingSuggestion(
            strategy=CoachingStrategy.SUBSTITUTIVE_REFORMULATION,
            original_fragment=sensitive,
            suggested_replacement=safe_prompt,
            rationale=(
                f"The original prompt contains {bt.lower()} data. This reformulation "
                f"replaces specific data with a synthetic placeholder whilst "
                f"preserving the analytical intent of your query."
            ),
            confidence=0.85,
        )

    def rewrite(
        self, annotations: list[RiskAnnotation], original_prompt: str
    ) -> CoachingSuggestion | None:
        """
        Build one rewrite that replaces every detected span at once.

        Returns None when no specific span was detected (replacing the whole
        prompt would leave the user nothing to send), and when normalisation
        changed the prompt: span offsets then refer to the normalised text, and
        a rewrite could carry an obfuscated copy of the value through.
        """
        blocks = [
            a.block for a in annotations
            if a.block.block_type.value in ("PII_FRAGMENT", "CREDENTIAL", "URL")
        ]
        if not blocks:
            return None
        # The free-text block carries the full normalised prompt the offsets refer to.
        full = next(
            (a.block.content for a in annotations if a.block.block_type.value == "FREE_TEXT"), None
        )
        if full != original_prompt:
            return None
        safe = full
        for b in sorted(blocks, key=lambda x: x.start_offset, reverse=True):
            placeholder = self.PLACEHOLDERS.get(b.block_type.value, "[REDACTED]")
            safe = safe[: b.start_offset] + placeholder + safe[b.end_offset :]
        return CoachingSuggestion(
            strategy=CoachingStrategy.SUBSTITUTIVE_REFORMULATION,
            original_fragment=", ".join(b.content for b in blocks)[:200],
            suggested_replacement=safe,
            rationale=(
                "Each detected value is replaced with a placeholder and the rest of "
                "your prompt is kept. Names and organisations are not detected: "
                "check for them before sending."
            ),
            confidence=0.90,
        )
