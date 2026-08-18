import os
import win32com.client

from letter_generator_workspace.classes.lat5 import Lat5
from letter_generator_workspace.constants.job_config import JOB_REGISTRY, AssessorDocumentType
from letter_generator_workspace.utils.barcode import insert_code128_barcode
from letter_generator_workspace.utils.pdf import convert_docx_to_pdf, extract_sample_page


# Import your isolated functional utility modules cleanly



class Lat5Loader:
    """Handles presentation rendering by orchestrating Word generation, barcode stamping, and PDF printing."""

    def __init__(self, output_dir: str):
        self.output_dir = output_dir
        # Pre-resolve system configuration properties directly from your global registry layout
        config = JOB_REGISTRY[AssessorDocumentType.LAT5]
        self.template_path = config.template_path
        self.file_prefix = config.file_prefix
        self.display_name = config.display_name

    def load(self, cleaned_records: list[Lat5], base_filename: str, notify_callback=None) -> win32com.client.CBR:
        """
        Executes uniform batch document generation, stamps barcodes, drives Word
        automation to output a master PDF layer, and saves out a 1-page sample testing file.
        """

        def update_status(text):
            if notify_callback:
                if callable(notify_callback):
                    notify_callback(text)
                elif hasattr(notify_callback, "update_status"):
                    notify_callback.update_status(text)

        word_app = None
        os.makedirs(self.output_dir, exist_ok=True)

        if not cleaned_records:
            update_status("⚠️ No cleaned LAT 5 domain instances available to load.")
            return None

        update_status("📋 Compiling database records for MailMerge matrix...")

        merge_records_list = []
        all_parcel_ids_list = []

        for lat5_item in cleaned_records:
            parcel_id = str(lat5_item.owner.parcel_id).strip() if lat5_item.owner.parcel_id else ""
            all_parcel_ids_list.append(parcel_id)

            # Determine if either Leased Equipment or Aircraft tracking variables are active
            # Assumes your domain object exposes these raw properties or you pass them via the item instance
            has_leased = str(getattr(lat5_item, "leased_equipment", "")).strip().upper() == "X"
            has_aircraft = str(getattr(lat5_item, "aircraft", "")).strip().upper() == "X"

            # Ternary evaluation: If either flag checks out as true, output "X", otherwise leave blank
            combined_asset_status = "X" if (has_leased or has_aircraft) else ""

            # Replicate standard numerical formatting constraints and map to your template fields
            merge_data = {
                "OWNERNAME": lat5_item.owner.owner_name,
                "PARID": parcel_id,
                "ALTID": lat5_item.owner.tax_bill_number,
                "ADDRESS1": lat5_item.address.address1,
                "ADDRESS2": lat5_item.address.address2,
                "ADDRESS3": lat5_item.address.city,  # Holds your pre-mapped City, State Zip string / blank
                "INVENTORY": self._format_numeric(lat5_item.inventory),
                "FIXED_ASSETS": self._format_numeric(lat5_item.fixed_assets),
                "LEASEHOLDS": self._format_numeric(lat5_item.leaseholds),
                "LEASED_EQUIPMENT_AND_AIRCRAFT": combined_asset_status,
                "TAXYR": lat5_item.owner.tax_year
            }
            merge_records_list.append(merge_data)

        # Standard absolute destination path assignments
        master_docx_path = os.path.normpath(
            os.path.join(self.output_dir, f"{self.file_prefix}_Mailmerge_{base_filename}.docx"))
        master_pdf_path = os.path.normpath(os.path.join(self.output_dir, f"{self.file_prefix}_{base_filename}.pdf"))
        test_sample_pdf_path = os.path.normpath(
            os.path.join(self.output_dir, f"test_{self.display_name}_{base_filename}.pdf"))

        # =========================================================================
        # STEP A: MERGE ALL ROWS INTO A SINGLE UNIFIED MASTER DOCX FILE
        # =========================================================================
        update_status("📝 Merging records into Master Word template...")
        from mailmerge import MailMerge
        with MailMerge(self.template_path) as document:
            document.merge_templates(merge_records_list, separator="page_break")
            document.write(master_docx_path)
        print(f"  > Saved Master Word document to: {master_docx_path}")

        # =========================================================================
        # STEP B: INJECT UNIQUE CODE 128 BARCODES SEPARATELY FOR EVERY RECIPIENT
        # =========================================================================
        update_status("🏷️ Drawing dynamic Code128 barcodes...")
        insert_code128_barcode(master_docx_path, master_docx_path, all_parcel_ids_list, self.output_dir)

        # =========================================================================
        # STEP C: CONVERT THE COMPLETE MASTER FILE INTO A SINGLE MASTER PDF
        # =========================================================================
        update_status("🖨️ Word converting Master document to PDF...")
        word_app = convert_docx_to_pdf(master_docx_path, master_pdf_path)
        print(f"  > Saved Master PDF document layer to: {master_pdf_path}")

        # =========================================================================
        # STEP D: EXTRACT FIRST PAGE TO GENERATE THE SINGLE TEST FILE
        # =========================================================================
        update_status("🔬 Extracting sample validation PDF sheet...")
        try:
            extract_sample_page(master_pdf_path, test_sample_pdf_path)
            print(f"  > Saved Single Page Validation File to: {test_sample_pdf_path}")
        except Exception as pdf_error:
            print(f"  ⚠️ Warning: Failed to extract sample page from master PDF: {pdf_error}")

        update_status("🚀 Wrapping up final cycles...")
        return word_app

    def _format_numeric(self, value) -> str:
        """Replicates float / int currency formatting rules securely."""
        if value is None or value == "":
            return ""
        try:
            val_float = float(str(value).replace(",", ""))
            if val_float % 1 == 0:
                return f"{int(val_float):,}"

            formatted_val = f"{val_float:,.2f}"
            return formatted_val[:-3] if formatted_val.endswith(".00") else formatted_val
        except (ValueError, TypeError):
            return str(value).strip()
