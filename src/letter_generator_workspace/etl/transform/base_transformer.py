"""
Data Ingestion Transformation Contracts
---------------------------------------
Description: Provides generic abstract infrastructure base classes to enforce
             uniform signature mapping contracts across all downstream ETL data transformers.

Author: Joseph Adogeri
Version: 1.0.0
Since: 2026-08-17
File: letter_generator_workspace/services/transformers/base_transformer.py
License: MIT
"""
from abc import ABC, abstractmethod
from typing import TypeVar, Generic
from ...classes.base_record import AssessorDocumentRecord

# T can only be AssessorDocumentRecord or one of its subclasses (like Lat5)
T = TypeVar('T', bound=AssessorDocumentRecord)

class RecordTransformer(ABC, Generic[T]):
    """Abstract Base Class enforcing standard transformation pipelines."""

    @abstractmethod
    def transform(self, raw_records: list[dict]) -> list[T]:
        """Maps an array of raw input data to a list of concrete domain records."""
        pass
