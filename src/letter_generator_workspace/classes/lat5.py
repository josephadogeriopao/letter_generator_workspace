"""
LAT-5 Personal Property Models
------------------------------
Description: Implements the Lat5 core class, mapping flattened field layouts 
             and sanitizing commercial inventory assets for MailMerge templates.

Author: Joseph Adogeri
Version: 1.0.0
Since: 2026-08-17
File: letter_generator_workspace/classes/lat5.py
License: MIT
"""
from .base_record import AssessorDocumentRecord
from .address import Address
from .owner import Owner


class Lat5(AssessorDocumentRecord):
    """Clean data container holding explicit field entities for a LAT-5 layout form."""

    def __init__(self, owner: Owner, address: Address, inventory: str, fixed_assets: str, leaseholds: str,
                 aircraft: str, leased_equipment: str) -> None:
        self.owner = owner
        self.address = address

        # Route through clean_field to safely capitalize text and filter NaN/None values
        self.inventory = self.clean_field(inventory)
        self.fixed_assets = self.clean_field(fixed_assets)
        self.leaseholds = self.clean_field(leaseholds)
        self.aircraft = self.clean_field(aircraft)
        self.leased_equipment = self.clean_field(leased_equipment)

        # Enforce validation requirements from the abstract parent class
        super().__init__()

    def validate_record(self) -> None:
        """Enforces structural completeness for a finalized LAT-5 document template."""
        if not self.owner or not self.address:
            raise ValueError("❌ Structural validation failure: Lat5 requires instantiated Owner and Address objects.")

    def to_dict(self) -> dict:
        """Returns the flat mapping layout required specifically for LAT-5 MailMerge templates."""
        owner_data = self.owner.to_dict() if hasattr(self.owner, 'to_dict') else {"owner": str(self.owner)}
        address_data = self.address.to_dict() if hasattr(self.address, 'to_dict') else {"address": str(self.address)}

        return {
            **owner_data,
            **address_data,
            "inventory": self.inventory,
            "fixed_assets": self.fixed_assets,
            "leaseholds": self.leaseholds,
            "aircraft": self.aircraft,
            "leased_equipment": self.leased_equipment
        }
