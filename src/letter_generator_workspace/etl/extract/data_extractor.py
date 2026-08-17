"""
Data Ingestion Extraction System
--------------------------------
Description: Reusable, object-oriented extraction module that dynamically processes
             JSON, XLS, and XLSX files into uniform Python record dictionaries.

Author: Joseph Adogeri
Version: 1.2.0
Since: 2026-08-17
File: letter_generator_workspace/services/extractor.py
License: MIT
"""
import json
import os
import pandas as pd


class DataExtractor:
    """Handles raw data extraction from multiple file formats into flat dictionary profiles."""

    def __init__(self) -> None:
        # Keeps track of the last processed file's row count for metrics/UI feedback
        self.last_record_count = 0

    def extract(self, file_path: str) -> list[dict]:
        """Orchestrates format sniffing and extracts clean dictionary structures from a given source path."""
        file_path = file_path.strip()
        file_path_lower = file_path.lower()

        # Pre-execution check: Ensure the requested source file actually exists
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"❌ Extraction failure: Target source file not found at '{file_path}'")

        print(f"🔍 Data Extractor opening file: {file_path}")

        if file_path_lower.endswith(".json"):
            records = self._extract_json(file_path)
        else:
            records = self._extract_excel(file_path, file_path_lower)

        # Structural check: Notify if the file was read successfully but contains zero data rows
        self.last_record_count = len(records)
        if self.last_record_count == 0:
            print(f"⚠️ Warning: Extracted dataset from '{file_path}' is completely empty.")

        return records

    def _extract_json(self, file_path: str) -> list[dict]:
        """Internal worker to extract raw JSON structures."""
        if os.path.getsize(file_path) == 0:
            return []

        with open(file_path, "r", encoding="utf-8") as f:
            raw_records = json.load(f)
        if isinstance(raw_records, dict):
            return [raw_records]
        return raw_records

    def _extract_excel(self, file_path: str, file_path_lower: str) -> list[dict]:
        """Internal worker to securely extract Excel binary data with format fallbacks."""
        _, ext = os.path.splitext(file_path_lower)

        try:
            if ext == ".xlsx":
                df = pd.read_excel(file_path, engine="openpyxl", header=0)
            elif ext == ".xls":
                df = pd.read_excel(file_path, engine="xlrd", header=0)
            else:
                df = pd.read_excel(file_path, header=0)

        except Exception as error:
            error_msg = str(error).lower()
            if "xlsx file; not supported" in error_msg or "bad zip file" in error_msg:
                print("💡 Extension mismatch detected! File is actually an XLSX layout. Swapping engine to openpyxl...")
                df = pd.read_excel(file_path, engine="openpyxl", header=0)
            else:
                raise error

        if df.empty:
            return []

        # Apply sanitation rules to the layout matrix matrix to strip spaces and clean out NaNs
        df.columns = df.columns.str.strip()
        df.dropna(how='all', inplace=True)
        df = df.fillna('')

        return df.to_dict(orient="records")
