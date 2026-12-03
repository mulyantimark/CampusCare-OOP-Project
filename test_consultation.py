# =====================================================================
# test_consultation.py - tests for Step 7 (vitals and consultation)
# Run with:  python test_consultation.py
# =====================================================================

from patients import StudentPatient, VisitorPatient
from services import TriageService
from vitals import MedicalVitals
from consultation import Consultation

print("--- Test 16: valid vitals ---")
vitals = MedicalVitals(36.8, 72, 65)
print(vitals.temperature, vitals.pulse, vitals.weight)

print("--- Test 17: invalid vitals are rejected ---")
for temp, pulse, weight in [(60, 70, 60), (37, -5, 60), (37, 70, 0)]:
    try:
        MedicalVitals(temp, pulse, weight)
    except ValueError as error:
        print("Rejected:", error)

print("--- Test 18: valid student consultation (PENDING -> CLEARED -> COMPLETED) ---")
student = StudentPatient("Nakato Faith", "P001", "S23B01/001", 80)
consult = Consultation(student, TriageService(5000), 36.8, 72, 65)
print("Status:", consult.status)
print("Cleared:", consult.clear())
print("Status:", consult.status)
print("Amount due: UGX", f"{consult.amount_due:,}")
consult.complete(0)
print("Status:", consult.status)

print("--- Test 19: low clearance is REJECTED and the student is unchanged ---")

low = StudentPatient("Mukasa Peter", "P005", "S23B01/003", 30)
rejected = Consultation(low, TriageService(5000), 37, 80, 70)
print("Cleared:", rejected.clear())
print("Status:", rejected.status)
print("Reason:", rejected.rejection_reason)
print("Clearance still:", low.tuition_clearance)

print("--- Test 20: illegal transitions are blocked ---")
visitor = VisitorPatient("Walk-in Visitor", "P003")
pending = Consultation(visitor, TriageService(5000), 37.2, 90, 60)
for action, target in [("complete", rejected), ("complete", pending), ("clear", consult)]:
    try:
        if action == "complete":
            target.complete(0)
        else:
            target.clear()
    except ValueError as error:
        print("Rejected:", error)

print("--- Test 21: overpayment is blocked ---")
pending.clear()
print("Amount due: UGX", f"{pending.amount_due:,}")
try:
    pending.complete(6000)
except ValueError as error:
    print("Rejected:", error)
print("Status after rejected payment:", pending.status)
pending.complete(5000)
print("Status after correct payment:", pending.status)

print("--- Test 22: status is read-only ---")
try:

    consult.status = "PENDING"
except AttributeError:
    print("Rejected: status cannot be changed directly.")
print("Status still:", consult.status)

print("--- Test 23: invalid vitals stop the consultation being created ---")
try:
    Consultation(student, TriageService(5000), 99, 70, 60)
except ValueError as error:
    print("Rejected:", error)
print("Vitals inside consultation:", consult.vitals.temperature, consult.vitals.pulse)