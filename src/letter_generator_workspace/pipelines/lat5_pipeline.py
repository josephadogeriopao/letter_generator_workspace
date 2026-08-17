from letter_generator_workspace.pipelines.base_pipeline import AssessorDocumentPipeline
from letter_generator_workspace.etl.transform.lat5_transformer import Lat5Transformer
from letter_generator_workspace.etl.load.lat5_loader import Lat5Loader


class Lat5Pipeline(AssessorDocumentPipeline):
    """Pipeline orchestration implementation for LAT 5 documents."""

    def get_transformer(self) -> Lat5Transformer:
        return Lat5Transformer()

    def generate_outputs(self, cleaned_records: list) -> None:
        # Instantiate your single-purpose loader module
        loader = Lat5Loader(output_dir=self.output_dir)

        # Delegate execution down to the load layer while passing UI notification hooks
        loader.load(cleaned_records, notify_callback=self.notify_ui)
