from letter_generator_workspace.etl.extract.data_extractor import DataExtractor


def main():
    print("Reading data input file ........................")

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