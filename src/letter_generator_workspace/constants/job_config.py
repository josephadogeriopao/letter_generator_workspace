"""
Job Configuration and Registry Blueprint
-----------------------------------------
Description: Defines centralized property configuration tracking types and uses
             an execution-aware resolver to safely bind document template assets.

Author: Joseph Adogeri
Version: 1.0.0
Since: 2026-08-17
File: job_config.py / constants.py
License: MIT
"""

from dataclasses import dataclass
from enum import Enum
import os
import sys
from typing import Final


class AssessorDocumentType(Enum):
    LAT5 = "LAT5"
    ASSESSMENT_NOTICE = "ASSESSMENT_NOTICE"


@dataclass(frozen=True)
class JobConfiguration:
    template_path: str
    folder_suffix: str
    display_name: str
    file_prefix: str


def get_asset_path(relative_path: str) -> str:
    """
    Resolves the absolute path for both development (PyCharm/CLI) and PyInstaller builds.
    Uses runtime entry point detection to ensure safe relative mapping.
    """
    # 1. Inside PyInstaller bundle: assets are directly in the temp root folder
    if hasattr(sys, "_MEIPASS"):
        return os.path.normpath(os.path.join(sys._MEIPASS, relative_path))

    # 2. Inside Local Dev: Detect where the main executing file (main.py/app.py) lives
    # This prevents subfolder nesting or current working directory from breaking paths
    entry_file = os.path.abspath(sys.argv[0] if sys.argv else __file__)
    entry_dir = os.path.dirname(entry_file)

    # Normalize folder array path to slice off 'src' if it's trapped in the path
    parts = entry_dir.split(os.sep)
    if "src" in parts:
        src_index = parts.index("src")
        project_root = os.sep.join(parts[:src_index])
        if project_root.endswith(":"):
            project_root += os.sep
    else:
        project_root = entry_dir

    return os.path.normpath(os.path.join(project_root, relative_path))


# Centralize template references using the execution-aware runtime resolver
JOB_REGISTRY: Final[dict[AssessorDocumentType, JobConfiguration]] = {
    AssessorDocumentType.LAT5: JobConfiguration(
        template_path=get_asset_path("templates/lat5_rejection_letter.docx"),
        folder_suffix="lat5_rejection_letters",
        display_name="LAT5 Rejection Letters",
        file_prefix="LAT5"
    ),
    AssessorDocumentType.ASSESSMENT_NOTICE: JobConfiguration(
        template_path=get_asset_path("templates/assessment_notice_letter.docx"),
        folder_suffix="assessment_notice_letter",
        display_name="Assessment Notice Letters",
        file_prefix="Assessment Notice"
    )
}
