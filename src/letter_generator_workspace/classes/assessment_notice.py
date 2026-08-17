"""
Assessment Document Models
--------------------------
Description: Implements the AssessmentNotice core class, mapping flattened field
             layouts and sanitizing numerical/text change strings for mail merges.

Author: Joseph Adogeri
Version: 1.0.1
Since: 2026-08-17
File: letter_generator_workspace/classes/assessment_notice.py
License: MIT
"""
from letter_generator_workspace.classes.base_record import AssessorDocumentRecord
from letter_generator_workspace.classes.address import Address
from letter_generator_workspace.classes.owner import Owner


class AssessmentNotice(AssessorDocumentRecord):
    """Clean data container holding explicit lowercase snake_case field entities for an Assessment Notice form."""

    def __init__(
            self,
            owner: Owner,
            address: Address,
            prop_addr: str,
            assessment_type: str,
            curyr_land_apr: str,
            prevyr_land_apr: str,
            land_apr_change: str,
            curyr_bldg_apr: str,
            prevyr_bldg_apr: str,
            bldg_apr_change: str,
            curyr_total_apr: str,
            prevyr_total_apr: str,
            totfmvchange: str,
            curyr_total_asmt: str,
            prevyr_total_asmt: str,
            totalasmtchange: str,
            curyr_he_exemption: str,
            prevyr_he_exemption: str,
            he_change: str,
            curyr_taxable_asmt: str,
            prevyr_taxable_asmt: str,
            taxable_asmt_change: str,
            pct_change: str,
            message: str,
            rolltype: str
    ) -> None:
        self.owner = owner
        self.address = address

        # Clean text descriptions using inherited clean_field structural tool
        self.prop_addr = self.clean_field(prop_addr)
        self.assessment_type = self.clean_field(assessment_type)

        # Pre-formatted string values sanitized globally to prevent NaN leakages
        self.curyr_land_apr = self.clean_field(curyr_land_apr)
        self.prevyr_land_apr = self.clean_field(prevyr_land_apr)
        self.land_apr_change = self.clean_field(land_apr_change)

        self.curyr_bldg_apr = self.clean_field(curyr_bldg_apr)
        self.prevyr_bldg_apr = self.clean_field(prevyr_bldg_apr)
        self.bldg_apr_change = self.clean_field(bldg_apr_change)

        self.curyr_total_apr = self.clean_field(curyr_total_apr)
        self.prevyr_total_apr = self.clean_field(prevyr_total_apr)
        self.totfmvchange = self.clean_field(totfmvchange)

        self.curyr_total_asmt = self.clean_field(curyr_total_asmt)
        self.prevyr_total_asmt = self.clean_field(prevyr_total_asmt)
        self.totalasmtchange = self.clean_field(totalasmtchange)

        self.curyr_he_exemption = self.clean_field(curyr_he_exemption)
        self.prevyr_he_exemption = self.clean_field(prevyr_he_exemption)
        self.he_change = self.clean_field(he_change)

        self.curyr_taxable_asmt = self.clean_field(curyr_taxable_asmt)
        self.prevyr_taxable_asmt = self.clean_field(prevyr_taxable_asmt)
        self.taxable_asmt_change = self.clean_field(taxable_asmt_change)

        self.pct_change = self.clean_field(pct_change)
        self.message = self.clean_field(message)
        self.rolltype = self.clean_field(rolltype)

        # Trigger abstract structural validation lifecycle check
        super().__init__()

    def validate_record(self) -> None:
        """Enforces structural completeness for a finalized Assessment Notice document template."""
        if not self.owner or not self.address:
            raise ValueError(
                "❌ Structural validation failure: AssessmentNotice requires instantiated Owner and Address objects.")

    def to_dict(self) -> dict:
        """Returns a flat, clean mapping layout where all output keys are lowercase snake_case."""
        # Unpack nested structures safely to prevent typing alignment errors
        owner_data = self.owner.to_dict() if hasattr(self.owner, 'to_dict') else self.owner.__dict__
        address_data = self.address.to_dict() if hasattr(self.address, 'to_dict') else self.address.__dict__

        return {
            **owner_data,
            **address_data,
            "prop_addr": self.prop_addr,
            "assessment_type": self.assessment_type,
            "curyr_land_apr": self.curyr_land_apr,
            "prevyr_land_apr": self.prevyr_land_apr,
            "land_apr_change": self.land_apr_change,
            "curyr_bldg_apr": self.curyr_bldg_apr,
            "prevyr_bldg_apr": self.prevyr_bldg_apr,
            "bldg_apr_change": self.bldg_apr_change,
            "curyr_total_apr": self.curyr_total_apr,
            "prevyr_total_apr": self.prevyr_total_apr,
            "totfmvchange": self.totfmvchange,
            "curyr_total_asmt": self.curyr_total_asmt,
            "prevyr_total_asmt": self.prevyr_total_asmt,
            "totalasmtchange": self.totalasmtchange,
            "curyr_he_exemption": self.curyr_he_exemption,
            "prevyr_he_exemption": self.prevyr_he_exemption,
            "he_change": self.he_change,
            "curyr_taxable_asmt": self.curyr_taxable_asmt,
            "prevyr_taxable_asmt": self.prevyr_taxable_asmt,
            "taxable_asmt_change": self.taxable_asmt_change,
            "pct_change": self.pct_change,
            "message": self.message,
            "rolltype": self.rolltype
        }
