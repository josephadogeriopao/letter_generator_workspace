import os
from letter_generator_workspace.pipelines.base_pipeline import AssessorDocumentPipeline
from letter_generator_workspace.etl.transform.lat5_transformer import Lat5Transformer
from letter_generator_workspace.etl.load.lat5_loader import Lat5Loader


class Lat5Pipeline(AssessorDocumentPipeline):
    """Orchestrates structured Extract, Transform, and bulk PDF generation workflows for LAT5."""

    def get_transformer(self):
        """Returns the specific transformer implementation instance."""
        return Lat5Transformer()

    def generate_outputs(self, cleaned_records) -> None:
        """Bypasses default isolated multi-file loops to process a single unified master batch layout generation job."""
        # 💡 FIX: Extract the base file name from the input file path (e.g., 'lat5_rejection')
        file_basename = os.path.basename(self.file_path)
        base_filename, _ = os.path.splitext(file_basename)

        word_app = None

        try:
            # Instantiate our updated bulk layout loader engine
            loader = Lat5Loader(output_dir=self.output_dir)

            # 💡 FIX: Pass base_filename cleanly into the load execution signature
            word_app = loader.load(
                cleaned_records=cleaned_records,
                base_filename=base_filename,  # Safely fulfills the required argument slot
                notify_callback=self.notify_ui
            )

        finally:
            # Safely release background automation system pointers
            if word_app is not None:
                try:
                    word_app.Quit()
                    print("Background Microsoft Word automation engine dropped safely.")
                except Exception:
                    pass
