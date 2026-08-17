import os
from mailmerge import MailMerge
from letter_generator_workspace.classes.lat5 import Lat5
from letter_generator_workspace.constants.job_config import JOB_REGISTRY, AssessorDocumentType

class Lat5Loader:
    """Handles the persisting/loading layer by rendering domain objects to Word templates."""

    def __init__(self, output_dir: str):
        self.output_dir = output_dir
        # Pre-resolve the absolute template path once during initialization
        self.template_path = JOB_REGISTRY[AssessorDocumentType.LAT5].template_path

    def load(self, cleaned_records: list[Lat5], notify_callback=None) -> None:
        """Iterates through domain models, transforms them to merge data, and outputs files."""
        if not cleaned_records:
            if notify_callback:
                notify_callback("⚠️ No cleaned LAT 5 domain instances found to load.")
            return

        total_records = len(cleaned_records)

        for index, lat5_item in enumerate(cleaned_records, start=1):
            account_num = lat5_item.owner.parcel_id if lat5_item.owner.parcel_id else f"unknown_acct_{index}"
            output_filename = f"LAT5_{account_num}.docx"
            output_path = os.path.join(self.output_dir, output_filename)

            if notify_callback:
                notify_callback(f"✍️ Merging LAT 5 document {index} of {total_records}...")

            # Map domain object cleanly to template keys
            merge_data = {
                "OWNERNAME": lat5_item.owner.owner_name,
                "PARID": lat5_item.owner.parcel_id,
                "ALTID": lat5_item.owner.tax_bill_number,
                "ADDRESS1": lat5_item.address.address1,
                "ADDRESS2": lat5_item.address.address2,
                "CITYNAME": lat5_item.address.city,
                "STATECODE": lat5_item.address.state,
                "ZIP1": lat5_item.address.zipcode,
                "INVENTORY": str(lat5_item.inventory),
                "FIXED_ASSETS": str(lat5_item.fixed_assets),
                "LEASEHOLDS": str(lat5_item.leaseholds),
                "AIRCRAFT": str(lat5_item.aircraft),
                "TAXYR": str(lat5_item.owner.tax_year)
            }

            with MailMerge(self.template_path) as document:
                document.merge(**merge_data)
                document.write(output_path)

        if notify_callback:
            notify_callback(f"📁 Successfully wrote {total_records} Word documents to output folder.")
