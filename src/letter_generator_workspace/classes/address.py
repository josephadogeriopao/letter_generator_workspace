"""
Data Structure Core Models
--------------------------
Description: Provides serializable infrastructure models for entities like Address
             to guarantee standardized layout formatting and text sanitation.

Author: Joseph Adogeri
Version: 1.0.1
Since: 2026-08-17
File: letter_generator_workspace/classes/address.py
License: MIT
"""
import json

from letter_generator_workspace.classes.serializable import SerializableEntity


class Address(SerializableEntity):
    def __init__(self, address1, address2, city, state, zipcode, address3=None):
        # Convert inputs to clean, uppercase strings; safely convert 'nan' or 'None' strings to pure empty strings
        self.address1 = self.clean_field(address1)
        self.address2 = self.clean_field(address2)
        self.address3 = self.clean_field(address3)
        self.city = self.clean_field(city)
        self.state = self.clean_field(state)
        self.zipcode = self.clean_field(zipcode)

    def __str__(self) -> str:
        parts = [self.address1, self.address2, self.city, self.state, self.zipcode]
        return ' '.join([p for p in parts if p])

    def __repr__(self) -> str:
        return f"Address(address1='{self.address1}', address2='{self.address2}' , address3='{self.address3}', city='{self.city}', state='{self.state}', zipcode='{self.zipcode}')"

    def to_dict(self) -> dict[str, str]:
        return {
            'address1': self.address1,
            'address2': self.address2,
            'address3': self.address3,
            'city': self.city,
            'state': self.state,
            'zipcode': self.zipcode
        }

    def to_json(self) -> str:
        """Returns a JSON string representation of the LAT-5 layout record."""
        return json.dumps(self.to_dict())
