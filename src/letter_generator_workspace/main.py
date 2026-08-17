import os
import sys
from dotenv import load_dotenv

from letter_generator_workspace.classes.lat5 import Lat5
from letter_generator_workspace.classes.address import Address
from letter_generator_workspace.classes.owner import Owner

# Import the new safe global registry object
from letter_generator_workspace.constants.pipeline_registry import PIPELINE_REGISTRY
from letter_generator_workspace.etl.extract.data_extractor import DataExtractor


def main() -> None:
    # 1. Automatically load configurations into environment workspace memory
    load_dotenv()

    # 2. Extract configuration tokens with programmatic fallback protections
    data_file_raw = os.getenv("DATA_FILE")
    output_dir_raw = os.getenv("OUTPUT_DIR")
    document_type = os.getenv("DOCUMENT_TYPE")

    # Safe structural assertion step ensuring no key file system hooks are missing
    if not all([data_file_raw, output_dir_raw]):
        print("❌ Critical System Launch Fault: Active variables mapping is incomplete in .env configuration layout.")
        print("👉 Ensure DATA_FILE and OUTPUT_DIR are defined.")
        sys.exit(1)

    # 3. Resolve absolute paths safely
    target_data_file = os.path.abspath(data_file_raw)
    chosen_base_dir = os.path.abspath(output_dir_raw)

    # 4. File target execution guard verification step
    if not os.path.exists(target_data_file):
        print(f"❌ Launch Fault: Source data file does not exist at location: {target_data_file}")
        sys.exit(1)
    # Create ONE instance
    extractor = DataExtractor()









    # Process file A
    notices = extractor.extract("C:\\Users\\joseph.adogeri\\Desktop\\test_app\\pp.xls")
    print(f"Processed {extractor.last_record_count} notice records.")

    # Process file B using the same instance
    lat5_records = extractor.extract("C:\\Users\\joseph.adogeri\\Desktop\\test_app\\real.xlsx")
    print(f"Processed {extractor.last_record_count} LAT-5 records.")

if __name__ == '__main__':
    main()