from typing import Any

from .base_transformer import RecordTransformer
from ...classes.owner import Owner
from ...classes.address import Address
from ...classes.lat5 import Lat5
from ...constants.attribute_map import ATTRIBUTES_MAP, Lat5LayoutConstants


class Lat5Transformer(RecordTransformer[Lat5]):
    """Worker class parsing raw rows into concrete Lat5 domain objects."""

    def transform(self, raw_records: list[dict]) -> list[Lat5]:
        """Maps raw row data into structural, concrete Lat5 object instances."""

        lat5_records: list[Any]  = []
        lat5_config: Lat5LayoutConstants = ATTRIBUTES_MAP["LAT5"]

        for row in raw_records:
            # 1. Map row properties safely via AttributeLibraryConstants attributes
            owner = Owner(
                owner_name=row.get(lat5_config.OWNERNAME, ""),
                parcel_id=row.get(lat5_config.PARID, ""),
                tax_bill_number=row.get(lat5_config.ALTID, ""),
                tax_year=row.get(lat5_config.TAXYR, 0),
            )
            address = Address(
                address1=row.get(lat5_config.ADDRESS1, ""),
                address2=row.get(lat5_config.ADDRESS2, ""),
                city=row.get(lat5_config.CITYNAME, ""),
                state=row.get(lat5_config.STATECODE, ""),
                zipcode=row.get(lat5_config.ZIP1, "")
            )

            # 2. Package objects inside the unified layout blueprint container
            lat5_form = Lat5(
                owner=owner,
                address=address,
                inventory=row.get(lat5_config.INVENTORY, ""),
                fixed_assets=row.get(lat5_config.FIXED_ASSETS, ""),
                leaseholds=row.get(lat5_config.LEASEHOLDS, ""),
                aircraft=row.get(lat5_config.AIRCRAFT, "")
            )

            # print("printing lat5",lat5_records.to_json())
            # 3. Keep the strong domain object type intact for upstream processors
            lat5_records.append(lat5_form)

        return lat5_records
