"""
Data Structure Core Models
--------------------------
Description: Implements the Owner data entity model, ensuring standardized 
             text cleaning and formatting for template property metrics.

Author: Joseph Adogeri
Version: 1.0.1
Since: 2026-08-17
File: letter_generator_workspace/classes/owner.py
License: MIT
"""
import json

from letter_generator_workspace.classes.serializable import SerializableEntity


class Owner(SerializableEntity):
    def __init__(self, owner_name: str, parcel_id: str, tax_bill_number: str, tax_year: int) -> None:
        # Route variables through inherited clean_field utility to eliminate NaN/None issues
        self.owner_name = self.clean_field(owner_name)
        self.parcel_id = self.clean_field(parcel_id)
        self.tax_bill_number = self.clean_field(tax_bill_number)

        # Keep tax_year numeric-safe or blank string if missing
        self.tax_year = self.clean_field(tax_year)

    def __str__(self) -> str:
        """Returns a user-friendly string description of the owner."""
        return f"{self.owner_name} (Parcel: {self.parcel_id})"

    def __repr__(self) -> str:
        """Technical debug string representing object creation footprint."""
        return f"Owner(owner_name='{self.owner_name}', parcel_id='{self.parcel_id}', tax_bill_number='{self.tax_bill_number}', tax_year='{self.tax_year}')"

    def to_dict(self) -> dict[str, str]:
        """Flattens the owner attributes into a dictionary for template generation."""
        return {
            "owner_name": self.owner_name,
            "parcel_id": self.parcel_id,
            "tax_bill_number": self.tax_bill_number,
            "tax_year": self.tax_year,
        }

    def to_json(self) -> str:
        """Flattens the owner attributes into a JSON string for template generation."""
        return json.dumps(self.to_dict())
