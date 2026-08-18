import os
import sys
import dataclasses
from dotenv import load_dotenv

from letter_generator_workspace.classes.lat5 import Lat5
from letter_generator_workspace.classes.address import Address
from letter_generator_workspace.classes.owner import Owner

# Import registries and schemas safely
from letter_generator_workspace.constants.pipeline_registry import PIPELINE_REGISTRY
from letter_generator_workspace.constants.attribute_map import ATTRIBUTES_MAP


def main() -> None:
    # 1. Automatically load configurations into environment workspace memory
    load_dotenv()

    # 2. Extract configuration tokens with programmatic fallback protections
    data_file_raw = os.getenv("DATA_FILE")
    output_dir_raw = os.getenv("OUTPUT_DIR")
    document_type = os.getenv("DOCUMENT_TYPE")

    print("=== Environment Variables ===")
    print(f"DATA_FILE: {data_file_raw}")
    print(f"OUTPUT_DIR: {output_dir_raw}")
    print(f"DOCUMENT_TYPE: {document_type}\n")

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

    # =========================================================================
    # 🔍 STEP 5: PRE-RUN PROFILE VALIDATION (Utilizing your .get() method)
    # =========================================================================
    targets_to_execute = {}

    if document_type and document_type.strip():
        target_key = document_type.strip().upper()

        # Guard Check A: Safely fetch the single requested template via your custom .get() method
        try:
            pipeline_class_reference = PIPELINE_REGISTRY.get(target_key)

            # Guard Check B: Verify mapping fields exist in Attributes Map
            if target_key not in ATTRIBUTES_MAP:
                print(
                    f"❌ Configuration Error: Specified DOCUMENT_TYPE '{target_key}' is missing its schema mapping inside ATTRIBUTES_MAP.")
                sys.exit(1)

            targets_to_execute = {target_key: pipeline_class_reference}
            print(f"🎯 Target Filter Active: Execution isolated specifically to layout profile '{target_key}'.")

        except KeyError:
            # Gather available names for clean user console reporting
            available_choices = [f.name.upper() for f in dataclasses.fields(PIPELINE_REGISTRY)]
            print(f"❌ Target Error: Specified DOCUMENT_TYPE '{target_key}' matches no known pipeline profiles.")
            print(f"👉 Available pipeline choices: {', '.join(available_choices)}")
            sys.exit(1)
    else:
        # Fallback: Loop over dataclass layout reflection parameters if no explicit document track was filtered
        print(f"🚀 Batch Processing Active: Sequencing all registered layout pipelines.")
        for field in dataclasses.fields(PIPELINE_REGISTRY):
            field_name_upper = field.name.upper()
            class_ref = getattr(PIPELINE_REGISTRY, field.name)
            if class_ref is not None:
                targets_to_execute[field_name_upper] = class_ref

    # =========================================================================
    # 🧪 PIPELINE EXECUTION LOOP UTILITY
    # =================================================────────────────========
    print("\nCommencing automated document processing loops...\n")

    for pipeline_type, pipeline_class_reference in targets_to_execute.items():
        print(f"⚙️ Setting up: [ {pipeline_type} ] Layout Process...")

        # Build document-specific dynamic sub-directories inside your output folder
        track_output_dir = os.path.join(chosen_base_dir, pipeline_type.lower())

        try:
            # Instantiate the concrete subclass dynamically via clean constructor signatures
            pipeline_instance = pipeline_class_reference(
                file_path=target_data_file,
                document_type=pipeline_type,  # 💡 FIXED: Explicitly added document_type argument
                output_dir=track_output_dir,
                ui_app=None  # Passing None since we are executing via CLI context loop
            )

            print(f"⚡ Running execution workflow logic for {pipeline_type}...")
            pipeline_instance.run_pipeline()
            print(f"✅ Completed target processing loop for {pipeline_type}.\n")

        except Exception as error:
            print(f"❌ Execution Fault processing pipeline operational context '{pipeline_type}': {error}\n")

    print("🏁 Processing sequence concluded.")

    # Keeping your original playground debugging logs intact
    print("\n--- Sandbox Playground Data Check ---")
    owner: Owner = Owner("John Doe", "12345-UNIVERSEST", "123456789", 2027)
    address: Address = Address("1234 BAKER ST", "SUITE B", "METAIRIE", "LA", "70002")
    lat5: Lat5 = Lat5(owner, address, "X", "X", "X", "x")
    print("Owner Properties:", owner.__dict__)
    print("Address Properties:", address.__dict__)
    print("Lat5 Properties:", lat5.__dict__)


if __name__ == '__main__':
    main()
