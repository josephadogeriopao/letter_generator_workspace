from abc import ABC, abstractmethod
import os
from typing import Any

# from letter_generator_workspace.etl.extract.data_extractor import load_raw_records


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

        # Step 1: Shared Extraction
        self.notify_ui("📋 Extracting raw dataset records...")
        # raw_records = load_raw_records(self.file_path)
        raw_records = []
        print("raw_records: ", raw_records[0])

        # Step 2: Polymorphic Transformation via Transformer Architecture
        self.notify_ui("⚡ Sanitizing database fields and building domain objects...")
        transformer = self.get_transformer()
        cleaned_records = transformer.transform(raw_records)
        print("cleaned_record 1: ", cleaned_records[0].to_json())

        # Step 3: Polymorphic Loading / Layout Generation
        self.notify_ui("🖨️ Generating final document layouts and rendering outputs...")
        self.generate_outputs(cleaned_records)

        self.notify_ui("🚀 Finished processing successfully!")
