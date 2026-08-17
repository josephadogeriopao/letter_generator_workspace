"""
Data Conversion Ingestion Unit Test Suite
-----------------------------------------
Description: Creates temporary custom text layout files using the tilde dialect,
             runs conversion logic, and asserts column exclusions and data truncations.

Author: Joseph Adogeri
Version: 1.0.0
Since: 2026-08-12
File: tests/test_converter.py
License: MIT
"""
import json

from letter_generator_workspace.classes.serializable import SerializableEntity


class Address(SerializableEntity):
    def __init__(self, address1, address2, city, state, zipcode):
        self.address1 = str(address1).strip().upper()
        self.address2 = str(address2).strip().upper()
        self.city = str(city).strip().upper()
        self.state = str(state).strip().upper()
        self.zipcode = str(zipcode).strip().upper()

    def __str__(self) -> str:
        return f'{self.address1} {self.address2} {self.city} {self.state} {self.zipcode}'

    def __repr__(self) -> str:
        return f'{self.address1}{self.address2} {self.city} {self.state} {self.zipcode}'

    def to_dict(self) -> dict[str, str]:
        return {
            'address1': self.address1,
            'address2': self.address2,
            'city': self.city,
            'state': self.state,
            'zipcode': self.zipcode
        }

    def to_json(self) -> str:
        """Returns a JSON string representation of the LAT-5 layout record."""
        return json.dumps(self.to_dict())
