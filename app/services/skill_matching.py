"""Whole-word skill lookup that understands aliases ("k8s" = "Kubernetes") and case rules."""

import re
from functools import lru_cache
from typing import List

from app.data.keyword_bank import CASE_SENSITIVE_SKILLS, SKILL_ALIASES


@lru_cache(maxsize=None)
def _pattern(spelling: str) -> re.Pattern:
    flags = 0 if spelling in CASE_SENSITIVE_SKILLS else re.IGNORECASE
    return re.compile(rf"(?<![a-zA-Z0-9]){re.escape(spelling)}(?![a-zA-Z0-9])", flags)


def spellings(canonical: str) -> List[str]:
    return [canonical, *SKILL_ALIASES.get(canonical, [])]


def skill_in_text(text: str, canonical: str) -> bool:
    return any(_pattern(sp).search(text) for sp in spellings(canonical))


def count_skill(text: str, canonical: str) -> int:
    return sum(len(_pattern(sp).findall(text)) for sp in spellings(canonical))
