from abc import ABC, abstractmethod
import os
from typing import Any

from letter_generator_workspace.etl.extract.data_extractor import DataExtractor


class AssessorDocumentPipeline(ABC):
    """Abstract Parent Class defining the operational blueprint for all document tracks."""

    def __init__(self, file_path: str, document_type: str, output_dir: str, ui_app=None) -> None:
        self.file_path = file_path
        self.document_type = document_type
        self.output_dir = output_dir
        self.ui_app = ui_app

    def notify_ui(self, status_text: str) -> None:
        """Safely pushes live text updates to the Tkinter status screen."""
        if self.ui_app and hasattr(self.ui_app, "update_status"):
            self.ui_app.update_status(status_text)

    @abstractmethod
    def get_transformer(self) -> Any:
        """Must return the specific RecordTransformer instance used for data parsing."""
        pass

    @abstractmethod
    def generate_outputs(self, cleaned_records: list[Any]) -> None:
        """Must implement custom MailMerge formatting layout logic from domain instances."""
        pass

    def run_pipeline(self) -> None:
        """Template method orchestrating the uniform execution flow across all documents."""
        os.makedirs(self.output_dir, exist_ok=True)

        # Step 1: Shared Extraction using your Object-Oriented Extractor Service
        self.notify_ui("📋 Extracting raw dataset records...")
        extractor = DataExtractor()
        raw_records = extractor.extract(self.file_path)
        print(f"raw_records loaded: {len(raw_records)}")
        for record in raw_records:
            print(f"record: {record}")

        # Structural Guard: Stop early if there is no data to process
        if not raw_records:
            print(
                f"⚠️ Pipeline Halted: Input data asset '{os.path.basename(self.file_path)}' contains 0 processable records.")
            self.notify_ui("⚠️ Omission Error: Target spreadsheet is completely empty.")
            return

        # Step 2: Polymorphic Transformation via Transformer Architecture
        self.notify_ui("⚡ Sanitizing database fields and building domain objects...")
        transformer = self.get_transformer()
        cleaned_records = transformer.transform(raw_records)
        print(f"cleaned_records transformed: {len(cleaned_records)}")
        for cleaned_record in cleaned_records:
            print(f"record: {cleaned_record.to_json()}")


        # Second Structural Guard: Ensure something survived your custom schema filters
        if not cleaned_records:
            print("⚠️ Pipeline Halted: Zero records survived transformer serialization rules.")
            self.notify_ui("⚠️ Validation Error: No rows passed configuration checks.")
            return

        # Safely log the first object attribute mapping for developer feedback metrics
        # (Using standard python properties since .to_json() might be a playground placeholder)
        print(f"Transformed objects built count: {len(cleaned_records)}")
        if hasattr(cleaned_records[0], "to_json"):
            print("cleaned_record 1: ", cleaned_records[0].to_json())
        else:
            print("cleaned_record 1: ", cleaned_records[0].__dict__)

        # Step 3: Polymorphic Loading / Layout Generation
        self.notify_ui("🖨️ Generating final document layouts and rendering outputs...")
        self.generate_outputs(cleaned_records)

        self.notify_ui("🚀 Finished processing successfully!")
