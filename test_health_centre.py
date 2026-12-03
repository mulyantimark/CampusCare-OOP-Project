# =====================================================================
# test_health_centre.py - tests for Step 8
# Run with:  python test_health_centre.py
# =====================================================================

from patients import StudentPatient, StaffPatient, VisitorPatient
from services import TriageService, PharmacyService
from health_centre import HealthCentre

centre = HealthCentre("Campus Health Centre")

print("--- Test 24: register patients ---")
centre.register_patient(StudentPatient("Nakato Faith", "P001", "S23B01/001", 80))
centre.register_patient(StudentPatient("Mukasa Peter", "P002", "S23B01/003", 30))
centre.register_patient(StaffPatient("Ms. Nambi", "P003", "Library", 5000))
centre.register_patient(VisitorPatient("Walk-in Visitor", "P004"))
print("Registered:", len(centre.list_patients()))

print("--- Test 25: duplicate ID and unknown patient are rejected ---")
try:
    centre.register_patient(VisitorPatient("Another Person", "P001"))
except ValueError as error:
    print("Rejected:", error)
print("Registered still:", len(centre.list_patients()))
try:
    centre.book_consultation("P999", TriageService(5000), 37, 70, 60)
except ValueError as error:
    print("Rejected:", error)

print("--- Test 26: valid student transaction ---")
c1 = centre.book_consultation("P001", TriageService(5000), 36.8, 72, 65)
print(c1, "cleared:", centre.clear_consultation(c1))

centre.complete_consultation(c1, 0)
print(c1, "status:", centre.find_consultation(c1).status)

print("--- Test 27: rejected transaction (low clearance) ---")
c2 = centre.book_consultation("P002", TriageService(5000), 37, 80, 70)
print(c2, "cleared:", centre.clear_consultation(c2))
print(c2, "status:", centre.find_consultation(c2).status)
print("Peter's clearance still:", centre.find_patient("P002").tuition_clearance)

print("--- Test 28: staff and visitor transactions (polymorphism) ---")
for pid, service in [("P003", PharmacyService("Paracetamol", 300, 20)),
                     ("P004", TriageService(5000))]:
    cid = centre.book_consultation(pid, service, 37, 75, 68)
    centre.clear_consultation(cid)
    consultation = centre.find_consultation(cid)
    print(f"{consultation.patient.name} owes UGX {consultation.amount_due:,}")
    centre.complete_consultation(cid, consultation.amount_due)
    print(cid, "status:", consultation.status)

print("--- Test 29: invalid vitals store nothing ---")
before = len(centre.list_consultations())
try:
    centre.book_consultation("P001", TriageService(5000), 99, 70, 60)
except ValueError as error:
    print("Rejected:", error)
print("Consultations before/after:", before, len(centre.list_consultations()))

print("--- Test 30: the registry is protected ---")
patients_copy = centre.list_patients()
patients_copy.clear()
print("Registered after clearing the copy:", len(centre.list_patients()))
try:

    print(centre.__patients)
except AttributeError:
    print("Rejected: the internal registry is private.")

print("--- Test 31: summary ---")
for status in ["COMPLETED", "REJECTED", "PENDING"]:
    print(status, ":", centre.count_by_status(status))
    