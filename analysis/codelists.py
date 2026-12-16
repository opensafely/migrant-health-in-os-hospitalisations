# #############################################################################
# Definition of codelists for migration status in OpenSAFELY-TPP
# - Author: Yamina Boukari
# - Bennett Institute for Applied Data Science, University of Oxford, 2026
# #############################################################################

# This script imports and defines the codelists used to identify migration status.

# Specifically, this script:
#   1) imports migration-related codelists used to generate
#      migration indicators and classify individuals by migration status,
#      which are based on the migration short data report project  

from ehrql import codelist_from_csv

# ==================================================
# Migration codelists
# ==================================================

all_migrant_codes = codelist_from_csv(
    "codelists/opensafely-migration-status.csv", 
    column="code")

uk_cob_codes = codelist_from_csv(
    "codelists/opensafely-born-in-the-uk.csv", 
    column="code")

cob_migrant_codes = codelist_from_csv(
    "codelists/opensafely-born-outside-the-uk.csv", 
    column="code")

immigra_status_excl_ref_and_asylum_codes = codelist_from_csv(
    "codelists/opensafely-immigration-status-excl-refugee-asylum.csv", 
    column="code")

asylum_refugee_migrant_codes = codelist_from_csv(
    "codelists/opensafely-asylum-or-refugee-status.csv", 
    column="code")

english_not_main_language_excl_interpreter_migrant_codes = codelist_from_csv(
    "codelists/opensafely-english-not-main-language.csv", 
    column="code")

interpreter_migrant_codes = codelist_from_csv(
    "codelists/opensafely-interpreter-required.csv", 
    column="code")

british_ethnicities_codes = codelist_from_csv(
    "codelists/opensafely-british-ethnicities.csv", 
    column="code")

date_of_uk_entry = codelist_from_csv(
    "codelists/opensafely-date-of-uk-entry.csv", 
    column="code")

# ==================================================
# Hospitalisation codelists
# ==================================================

acsc_icd10 = codelist_from_csv(
    "codelists/bristol-ambulatory-care-sensitive-conditions-acscs-nhs-19-condition-definition-icd-10.csv",
    column="code")

acsc_snomed = codelist_from(
    "codelists/bristol-ambulatory-care-sensitive-conditions-acscs-19-condition-definition-snomed-ct.csv",
    column="code"
)

mental_health_codes = codelist_from_csv(
    "codelists/opensafely-mental-and-behavioural-disorders-icd-10.csv",
    column=code
)



