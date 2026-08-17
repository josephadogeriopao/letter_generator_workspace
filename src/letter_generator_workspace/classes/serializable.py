"""
Data Structure Core Models
--------------------------
Description: Universal root mixin enforcing dictionary conversion, static
             field sanitation, and consistent cross-platform JSON generation.

Author: Joseph Adogeri
Version: 1.1.0
Since: 2026-08-17
File: letter_generator_workspace/classes/serializable.py
License: MIT
"""
import json
from abc import ABC, abstractmethod
from typing import Any


class SerializableEntity(ABC):
    """Universal root mixin enforcing dictionary conversion, field sanitation, and JSON generation."""

    @abstractmethod
    def to_dict(self) -> dict:
        """Must be implemented by every subclass to return its specific dictionary structure."""
        pass

    def to_json(self, indent: int = None) -> str:
        """Globally handles JSON serialization by calling the child's explicit to_dict layout."""
        return json.dumps(self.to_dict(), indent=indent, ensure_ascii=False)

    @staticmethod
    def clean_field(val: Any) -> str:
        """
        Global sanitation utility to convert missing/empty values (like NaN or None)
        into a uniform, cleaned uppercase string for data consistency.
        """
        if val is None:
            return ''

        s = str(val).strip().upper()
        return '' if s in ('NAN', 'NONE', '') else s
