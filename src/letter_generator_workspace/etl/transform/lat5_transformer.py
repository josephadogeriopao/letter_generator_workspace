from typing import Any
import pandas as pd

from .base_transformer import RecordTransformer
from ...classes.owner import Owner
from ...classes.address import Address
from ...classes.lat5 import Lat5
from ...constants.attribute_map import ATTRIBUTES_MAP, Lat5LayoutConstants


class Lat5Transformer(RecordTransformer[Lat5]):
    """Worker class parsing raw rows into concrete Lat5 domain objects."""

    def _resolve_field(self, row: dict, config_field: Any, default: Any = "") -> Any:
        """Helper method that dynamically evaluates whether a field is a tuple variant or string key."""
        if isinstance(config_field, (tuple, list)):
            for variant in config_field:
                variant_str = str(variant).strip()
                if variant_str in row:
                    return row[variant_str]
            return default

        return row.get(str(config_field).strip(), default)

    def transform(self, raw_records: list[dict]) -> list[Lat5]:
        """Maps raw row data into structural, concrete Lat5 object instances with layout shifting."""

        lat5_records: list[Any] = []
        lat5_config: Lat5LayoutConstants = ATTRIBUTES_MAP["LAT5"]

        for row in raw_records:
            sanitized_row = {str(k).strip(): v for k, v in row.items()}

            # 1. Resolve multi-variant identification headers dynamically
            owner_name = self._resolve_field(sanitized_row, lat5_config.OWNERNAME).upper()
            parcel_id = self._resolve_field(sanitized_row, lat5_config.PARID).upper()
            tax_bill = self._resolve_field(sanitized_row, lat5_config.ALTID).upper()
            tax_year = self._resolve_field(sanitized_row, lat5_config.TAXYR, default="0")

            # 2. Resolve multi-variant address layout mappings dynamically
            raw_addr1 = str(self._resolve_field(sanitized_row, lat5_config.ADDRESS1)).strip().upper()
            raw_addr2 = str(self._resolve_field(sanitized_row, lat5_config.ADDRESS2)).strip().upper()
            raw_city = str(self._resolve_field(sanitized_row, lat5_config.CITYNAME)).strip().upper()
            raw_state = str(self._resolve_field(sanitized_row, lat5_config.STATECODE)).strip().upper()
            raw_zip = str(self._resolve_field(sanitized_row, lat5_config.ZIP1)).strip()

            raw_aircraft = self._resolve_field(sanitized_row, lat5_config.AIRCRAFT)
            raw_leased_equipment = self._resolve_field(sanitized_row, lat5_config.LEASED_EQUIPMENT)

            # Compile your standardized City, State Zip string
            city_state_zip = f"{raw_city}, {raw_state} {raw_zip}".strip()

            # =========================================================================
            # 📦 CONDITIONAL ADDRESS SHIFTING & LAYOUT REPLACEMENT
            # =========================================================================
            # If a modern file uses ADDR3 instead of ADDR2, handle that fallback first
            if not raw_addr2 and "ADDR3" in sanitized_row:
                raw_addr2 = str(sanitized_row["ADDR3"]).strip().upper()

            # If Address 2 is null or empty, replace it with the City/State/Zip string
            # and leave Address 3 completely blank to prevent empty line gaps in Word.
            if not raw_addr2:
                final_address2 = city_state_zip
                final_address3 = ""
            else:
                # If Address 2 has value, keep it and place City/State/Zip in Address 3
                final_address2 = raw_addr2
                final_address3 = city_state_zip

            owner = Owner(
                owner_name=str(owner_name).strip().upper(),
                parcel_id=str(parcel_id).strip().upper(),
                tax_bill_number=str(tax_bill).strip(),
                tax_year=str(tax_year).strip(),
            )

            # Map directly into the slots your Word document template expects
            address = Address(
                address1=raw_addr1,
                address2=final_address2,  # Becomes ADDRESS2 (City/State/Zip or Suite Info)
                city=final_address3,      # Becomes ADDRESS3 (City/State/Zip or Blank)
                state=raw_state,          # Kept for object consistency
                zipcode=raw_zip           # Kept for object consistency
            )

            # 3. Package objects inside the unified layout blueprint container
            lat5_form = Lat5(
                owner=owner,
                address=address,
                inventory=sanitized_row.get(lat5_config.INVENTORY, ""),
                fixed_assets=sanitized_row.get(lat5_config.FIXED_ASSETS, ""),
                leaseholds=sanitized_row.get(lat5_config.LEASEHOLDS, ""),
                aircraft=raw_aircraft,
                leased_equipment=raw_leased_equipment
            )

            lat5_records.append(lat5_form)

        return lat5_records
