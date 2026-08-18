from dataclasses import dataclass

# ==========================================
# ⚙️ CONSTANTS & LAYOUT MAPPING DEFINITIONS
# ==========================================

@dataclass(frozen=True)
class AssessmentLayoutConstants:
    """Standardized source file fields for property assessment and valuation notices."""
    # Identification & Layout Metadata
    CURTAXYR: str = 'CURTAXYR'
    CURTAX: str = 'CURTAX'
    PARID: str = 'PARID'
    TAX_BILL_NO: str = 'TAX_BILL_NO'
    ROLLTYPE: str = 'ROLLTYPE'
    WARD: str = 'WARD'
    ASSESSMENT_TYPE: str = 'ASSESSMENT_TYPE'
    MESSAGE: str = 'MESSAGE'
    REVISED_NOTICE: str = 'REVISED_NOTICE'

    # Entity Information
    OWNER: str = 'OWNER'

    # Mailing & Property Address Specifications
    OWNER_ADDR1: str = 'OWNER_ADDR1'
    OWNER_ADDR2: str = 'OWNER_ADDR2'
    OWNER_CITY: str = 'OWNER_CITY'
    OWNER_STATE: str = 'OWNER_STATE'
    OWNER_ZIP: str = 'OWNER_ZIP'
    PROP_ADDR: str = 'PROP_ADDR'

    # Valuation & Change Analytics
    CURYR_LAND_APR: str = 'CURYR_LAND_APR'
    PREVYR_LAND_APR: str = 'PREVYR_LAND_APR'
    LAND_APR_CHANGE: str = 'LAND_APR_CHANGE'
    CURYR_BLDG_APR: str = 'CURYR_BLDG_APR'
    PREVYR_BLDG_APR: str = 'PREVYR_BLDG_APR'
    BLDG_APR_CHANGE: str = 'BLDG_APR_CHANGE'
    CURYR_TOTAL_APR: str = 'CURYR_TOTAL_APR'
    PREVYR_TOTAL_APR: str = 'PREVYR_TOTAL_APR'
    TOTFMVCHANGE: str = 'TOTFMVCHANGE'

    # Assessed Values & Exemptions
    CURYR_TOTAL_ASMT: str = 'CURYR_TOTAL_ASMT'
    PREVYR_TOTAL_ASMT: str = 'PREVYR_TOTAL_ASMT'
    TOTALASMTCHANGE: str = 'TOTALASMTCHANGE'
    CURYR__HE_EXEMPTION: str = 'CURYR__HE_EXEMPTION'
    PREVYR_HE_EXEMPTION: str = 'PREVYR_HE_EXEMPTION'
    HE_CHANGE: str = 'HE_CHANGE'
    CURYR_TAXABLE_ASMT: str = 'CURYR_TAXABLE_ASMT'
    PREVYR_TAXABLE_ASMT: str = 'PREVYR_TAXABLE_ASMT'
    TAXABLE_ASMT_CHANGE: str = 'TAXABLE_ASMT_CHANGE'
    PCT_CHANGE: str = 'pct change'

    # Personal Property Totals
    CURYR_PPTAXABLE_TOTAL: str = 'CURYR_PPTAXABLE_TOTAL'
    PREVYR_PPTAXABLE_TOTAL: str = 'PREVYR_PPTAXABLE_TOTAL'
    PPASMTCHANGE: str = 'PPASMTCHANGE'


@dataclass(frozen=True)
class Lat5LayoutConstants:
    """Standardized source file fields for LAT-5 personal property asset declarations."""
    # Identification Fallbacks
    PARID: tuple[str, ...] = ('PARID','PARCELID','PARCEL_ID','PARCEL')
    OWNERNAME: tuple[str, ...] = ('OWNER', 'OWNER_NAME', 'OWN1', 'OWNERNAME')
    ALTID: tuple[str, ...] = ('ALTID','ALT_ID', 'TAXBILL', 'TAX_BILL','TAX_BILL_NO')
    TAXYR: tuple[str, ...] = ('TAXYR', 'TAX_YEAR', 'TAX_YR', 'CURTAXYR')

    # Layout Address Map
    ADDRESS1: tuple[str, ...] = ('ADDRESS1', 'ADDR1')
    ADDRESS2: tuple[str, ...] = ('ADDRESS2', 'ADDR2')
    ADDRESS3: tuple[str, ...] = ('ADDRESS3', 'ADDR3')
    CITYNAME: tuple[str, ...] = ('CITYNAME', 'CITY')
    STATECODE: tuple[str, ...] = ('STATECODE', 'STATE')
    ZIP1: tuple[str, ...] =  ('ZIP1', 'ZIPCODE')

    # Structural Assets
    INVENTORY: str = 'INVENTORY'
    FIXED_ASSETS: str = 'FIXED_ASSETS'
    LEASEHOLDS: str = 'LEASEHOLDS'
    AIRCRAFT: tuple[str, ...] = ('AIRCRAFT', 'AIRCRAFTS')
    LEASED_EQUIPMENT: tuple[str, ...] = ('LEASED_EQUIPMENT','LEASED_EQUIPMENTS','LEASED EQUIPMENT','LEASED EQUIPMENTS')


# =====================================================================
# 🏛️ Unified Attribute Map Registry (Access via Key -> Class -> Member)
# =====================================================================
# This map allows you to resolve mapping variants programmatically by name.
ATTRIBUTES_MAP = {
    "ASSESSMENT": AssessmentLayoutConstants(),
    "LAT5": Lat5LayoutConstants()
}

