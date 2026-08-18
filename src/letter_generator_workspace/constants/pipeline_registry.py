from dataclasses import dataclass
from typing import Type

# from ..pipelines.assessment_notice_pipeline import AssessmentNoticePipeline
from ..pipelines.lat5_pipeline import Lat5Pipeline
from ..pipelines.base_pipeline import AssessorDocumentPipeline


@dataclass(frozen=True)
class PipelineRegistryLibrary:
    """Central repository mapping document types to their respective pipeline classes."""
    LAT5: Type[AssessorDocumentPipeline] = Lat5Pipeline
    # ASSESSMENT_NOTICE: Type[AssessorDocumentPipeline] = AssessmentNoticePipeline

    def get(self, key: str) -> Type[AssessorDocumentPipeline]:
        """Safely fetch a pipeline class by its string key name."""
        try:
            return getattr(self, key.upper())
        except AttributeError:
            raise KeyError(f"Invalid pipeline layout type requested: '{key}'")


# Instantiate globally for lookup safety
PIPELINE_REGISTRY = PipelineRegistryLibrary()
