from ehrql import INTERVAL
from ehrql.tables.tpp import apcs, ec

from analysis.codelists import (
    acsc_icd10,
    mental_health_codes,
)

# ============================================================
# Base event definitions
# ============================================================

# Hospital admissions during the interval
hospital_admissions = apcs.where(
    apcs.admission_date.is_during(INTERVAL)
)

# A&E attendances during the interval
ae_attendances = ec.where(
    ec.arrival_date.is_during(INTERVAL)
)

# ============================================================
# Admission method codes
# ============================================================

planned_admissions_codes = [
    "11", "12", "13", "81", "2C", "82", "83", "31", "32" # birth admissions included in alignment with winter pressures project
]

unplanned_admissions_codes = [
    "21", "22", "23", "24", "25",
    "2A", "2B", "2D", "28"
]

# ============================================================
# Outcome 1: Planned hospital admissions, any cause
# ============================================================

planned_admissions = hospital_admissions.where(
    hospital_admissions.admission_method.is_in(
        planned_admissions_codes
    )
)

# ============================================================
# Outcome 2: Unplanned hospital admissions, any cause
# ============================================================

unplanned_admissions = hospital_admissions.where(
    hospital_admissions.admission_method.is_in(
        unplanned_admissions_codes
    )
)

# ============================================================
# Outcome 3: Unplanned admissions due to ACSCs
# ============================================================

unplanned_acsc_admissions = unplanned_admissions.where(
    unplanned_admissions.primary_diagnosis.is_in(acsc_icd10)
)


# ============================================================
# Outcome 4: Unplanned admissions due to UCSCs
# ============================================================

unplanned_ucsc_admissions = unplanned_admissions.where(
    unplanned_admissions.primary_diagnosis.is_in(ucsc_codes)
)

# ============================================================
# Outcome 5: Hospital admissions due to mental health causes
# ============================================================

mental_health_admissions = hospital_admissions.where(
    hospital_admissions.primary_diagnosis.is_in(
        mental_health_codes
    )
)


# ============================================================
# Outcome 6: A&E attendances
# ============================================================

# Defined above using the ec table.

# ============================================================
# Outcome 7: A&E attendances due to ACSCs
# ============================================================

acsc_ae_attendances. = ae_attendances.where(
    ae_attendances.
)




# ============================================================
# Patient-level outcome counts
# ============================================================

outcomes = {
    "planned_admissions":
        planned_admissions.count_for_patient(),

    "unplanned_admissions":
        unplanned_admissions.count_for_patient(),

    "unplanned_acsc_admissions":
        unplanned_acsc_admissions.count_for_patient(),

    "unplanned_ucsc_admissions":
        unplanned_ucsc_admissions.count_for_patient(),

    "mental_health_admissions":
        mental_health_admissions.count_for_patient(),

    "ae_attendances":
        ae_attendances.count_for_patient(),
}