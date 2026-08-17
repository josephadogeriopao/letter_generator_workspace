from dataclasses import dataclass

# ==========================================
# ⚙️ CONSTANTS & LAYOUT MAPPING DEFINITIONS
# ==========================================

@dataclass(frozen=True)
class DocumentTypeConstants:
    """Standardized source file fields for LAT-5 personal property asset declarations."""
    # Identification Fallbacks
    LAT5: tuple[str, ...] = ('LAT5','LAT 5', 'REJECTION LETTER')
    ASSESSMENT_NOTICE: tuple[str, ...] = ('ASSESSMENT_NOTICE', 'ASSESSMENT NOTICE')

document_type_constants = DocumentTypeConstants()