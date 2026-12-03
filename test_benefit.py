# =====================================================================
# test_benefit.py - tests for Step 9 (staff benefit is really used up)
# Run with:  python test_benefit.py
# =====================================================================

from patients import StudentPatient, StaffPatient, VisitorPatient
from services import TriageService, PharmacyService
from consultation import Consultation

print("--- Test 32: staff benefit is deducted after completion ---")
nambi = StaffPatient("Ms. Nambi", "P003", "Library", 5000)
visit = Consultation(nambi, PharmacyService("Paracetamol", 300, 20), 37, 75, 68)
visit.clear()
print("Amount due: UGX", f"{visit.amount_due:,}")
print("Completed:", visit.complete(visit.amount_due))
print("Benefit balance now: UGX", f"{nambi.benefit_balance:,}")

print("--- Test 33: a used-up benefit means the staff member pays in full ---")
visit2 = Consultation(nambi, TriageService(5000), 37, 75, 68)
visit2.clear()
print("Amount due: UGX", f"{visit2.amount_due:,}")
visit2.complete(visit2.amount_due)
print("Benefit balance still: UGX", f"{nambi.benefit_balance:,}")

print("--- Test 34: two cleared visits cannot overspend one benefit ---")
opio = StaffPatient("Mr. Opio", "P010", "Admin", 8000)
first = Consultation(opio, TriageService(5000), 37, 70, 70)
second = Consultation(opio, TriageService(5000), 37, 70, 70)
first.clear()
second.clear()
print("Both cleared. Due:", first.amount_due, "and", second.amount_due)
print("First completed:", first.complete(0))

print("Balance after first: UGX", f"{opio.benefit_balance:,}")
print("Second completed:", second.complete(0))
print("Second status:", second.status)
print("Reason:", second.rejection_reason)
print("Balance after rejection: UGX", f"{opio.benefit_balance:,}")

print("--- Test 35: students and visitors are unaffected (same call) ---")
student = StudentPatient("Nakato Faith", "P001", "S23B01/001", 80)
visitor = VisitorPatient("Walk-in Visitor", "P004")
for person in [student, visitor]:
    c = Consultation(person, TriageService(5000), 37, 72, 65)
    c.clear()
    c.complete(c.amount_due)
    print(person.name, "->", c.status)
print("Tuition clearance still:", student.tuition_clearance)

print("--- Test 36: a negative benefit amount is rejected ---")
try:
    opio.apply_benefit(-5)
except ValueError as error:
    print("Rejected:", error)
print("Balance still: UGX", f"{opio.benefit_balance:,}")

