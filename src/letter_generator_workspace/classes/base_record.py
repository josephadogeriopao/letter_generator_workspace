"""
Core Document Infrastructure
----------------------------
Description: Intermediate abstract class providing shared processing hooks,
             validation, and normalization tools for downstream Assessor letters.

Author: Joseph Adogeri
Version: 1.0.0
Since: 2026-08-17
File: letter_generator_workspace/classes/document_record.py
License: MIT
"""
from abc import abstractmethod
from typing import Any
from .serializable import SerializableEntity


class AssessorDocumentRecord(SerializableEntity):
    """Intermediate abstract parent class specializing in document processing fields."""

    def __init__(self, **kwargs: Any) -> None:
        """
        Base constructor that handles loose ingestion.
        Enforces child structural compliance during runtime instantiation.
        """
        # Automatically run child-enforced structural validation
        self.validate_record()

    @abstractmethod
    def validate_record(self) -> None:
        """
        Must be implemented by every child document subclass to enforce
        explicit fields and protect template engine injection boundaries.
        """
        pass
