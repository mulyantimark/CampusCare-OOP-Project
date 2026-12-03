# =====================================================================
# main.py - tests and demo for CampusCare
# CSC2105 Object-Oriented Programming Project (Group 7)
#
# This is a MODEL of a typical university health centre, built for
# learning. It is NOT the official system or policy of any institution.
#
# PROJECT ASSUMPTIONS (our own, stated as the exam allows):
#   - Students with tuition clearance >= 50% pay UGX 0 for services.
#   - Staff are covered until their benefit balance runs out, then pay the difference.
#   - Visitors pay the full cost.
# =====================================================================

# Our own files are "modules". These lines bring classes from
# patients.py and services.py into this file.
from patients import Patient, StudentPatient, StaffPatient, VisitorPatient
from services import MedicalService, TriageService, PharmacyService, LabTestService


# =====================================================================
# TESTS - run with:  python main.py
# This block runs only when this file is run directly.
# =====================================================================
if __name__ == "__main__":
    print("--- Test 1: valid objects ---")
    student = StudentPatient("Nakato Faith", "P001", "S23B01/001", 80)
    staff = StaffPatient("Dr. Okello", "P002", "Computing", 500000)
    visitor = VisitorPatient("Walk-in Visitor", "P003")
    print(student.name, student.tuition_clearance)
    print(staff.name, staff.benefit_balance)
    print(visitor.name)

    print("--- Test 2: invalid input is rejected ---")
    try:
        StudentPatient("   ", "P004", "S23B01/002", 50)
    except ValueError as error:
        print("Rejected:", error)

    try:
        student.tuition_clearance = 150
    except ValueError as error:
        print("Rejected:", error)

    print("--- Test 3: rejected change left the object unchanged ---")
    print(student.tuition_clearance)

    print("--- Test 4: POLYMORPHISM - same call, different behaviour ---")
    # One loop, three patient types, ONE method name.
    # The loop never checks which type each patient is.
    for patient in [student, staff, visitor]:
        print(f"{patient.name} pays UGX {patient.calculate_payable(20000):,}")

    print("--- Test 5: student with insufficient clearance is rejected ---")
    low_clearance = StudentPatient("Mukasa Peter", "P005", "S23B01/003", 30)
    try:
        low_clearance.calculate_payable(20000)
    except ValueError as error:
        print("Rejected:", error)
    print("Clearance after rejection:", low_clearance.tuition_clearance)

    print("--- Test 6: staff with a small balance pays the difference ---")
    small_staff = StaffPatient("Ms. Nambi", "P006", "Library", 5000)
    print(f"{small_staff.name} owes UGX {small_staff.calculate_payable(20000):,}")
    print(f"Benefit balance is still UGX {small_staff.benefit_balance:,}")

    print("--- Test 7: negative cost is rejected ---")
    try:
        visitor.calculate_payable(-500)
    except ValueError as error:
        print("Rejected:", error)

    print("--- Test 8: abstract Patient cannot be created directly ---")
    try:
        Patient("Nobody", "P999")
    except TypeError:
        print("Rejected: Patient is abstract and cannot be instantiated.")

    print("--- Test 9: wrong data types are rejected cleanly ---")
    try:
        StudentPatient("Ann Test", "P007", "S23B01/004", "abc")
    except ValueError as error:
        print("Rejected:", error)

    try:
        StaffPatient("Mr. Test", "P008", "Admin", -100)
    except ValueError as error:
        print("Rejected:", error)

    print("--- Test 10: empty reg_no and department are rejected ---")
    try:
        StudentPatient("Ann Test", "P009", "", 50)
    except ValueError as error:
        print("Rejected:", error)

    try:
        StaffPatient("Mr. Test", "P010", "   ", 1000)
    except ValueError as error:
        print("Rejected:", error)

    print("--- Test 11: patient ID is read-only ---")
    try:
        student.patient_id = "HACKED"
    except AttributeError:
        print("Rejected: patient ID cannot be changed.")
    print("ID is still:", student.patient_id)

    # ---------------- NEW in Step 6 ----------------
    print("--- Test 12: POLYMORPHISM with services - same call, different pricing ---")
    services = [
        TriageService(5000),
        PharmacyService("Paracetamol", 300, 20),
        LabTestService("Malaria Test", 8000),
    ]
    # One loop, three service types, ONE method name.
    for service in services:
        print(f"{service.service_name}: UGX {service.calculate_cost():,}")

    print("--- Test 13: invalid service data is rejected ---")
    try:
        PharmacyService("   ", 300, 5)
    except ValueError as error:
        print("Rejected:", error)

    try:
        PharmacyService("Amoxicillin", -50, 5)
    except ValueError as error:
        print("Rejected:", error)

    try:
        PharmacyService("Amoxicillin", 300, 0)
    except ValueError as error:
        print("Rejected:", error)

    print("--- Test 14: abstract MedicalService cannot be created directly ---")
    try:
        MedicalService("Nothing")
    except TypeError:
        print("Rejected: MedicalService is abstract and cannot be instantiated.")

    print("--- Test 15: BOTH hierarchies working together ---")
    # service.calculate_cost() gives the bill; patient.calculate_payable(bill)
    # gives what the patient pays. No isinstance checks anywhere.
    for service in services:
        bill = service.calculate_cost()
        print(f"{service.service_name}: {visitor.name} pays UGX "
              f"{visitor.calculate_payable(bill):,} | {small_staff.name} pays UGX "
              f"{small_staff.calculate_payable(bill):,}")# =====================================================================
# main.py - tests and demo for CampusCare
# CSC2105 Object-Oriented Programming Project (Group 7)
#
# This is a MODEL of a typical university health centre, built for
# learning. It is NOT the official system or policy of any institution.
#
# PROJECT ASSUMPTIONS (our own, stated as the exam allows):
#   - Students with tuition clearance >= 50% pay UGX 0 for services.
#   - Staff are covered until their benefit balance runs out, then pay the difference.
#   - Visitors pay the full cost.
# =====================================================================

# Our own files are "modules". These lines bring classes from
# patients.py and services.py into this file.
from patients import Patient, StudentPatient, StaffPatient, VisitorPatient
from services import MedicalService, TriageService, PharmacyService, LabTestService


# =====================================================================
# TESTS - run with:  python main.py
# This block runs only when this file is run directly.
# =====================================================================
if __name__ == "__main__":
    print("--- Test 1: valid objects ---")
    student = StudentPatient("Nakato Faith", "P001", "S23B01/001", 80)
    staff = StaffPatient("Dr. Okello", "P002", "Computing", 500000)
    visitor = VisitorPatient("Walk-in Visitor", "P003")
    print(student.name, student.tuition_clearance)
    print(staff.name, staff.benefit_balance)
    print(visitor.name)

    print("--- Test 2: invalid input is rejected ---")
    try:
        StudentPatient("   ", "P004", "S23B01/002", 50)
    except ValueError as error:
        print("Rejected:", error)

    try:
        student.tuition_clearance = 150
    except ValueError as error:
        print("Rejected:", error)

    print("--- Test 3: rejected change left the object unchanged ---")
    print(student.tuition_clearance)

    print("--- Test 4: POLYMORPHISM - same call, different behaviour ---")
    # One loop, three patient types, ONE method name.
    # The loop never checks which type each patient is.
    for patient in [student, staff, visitor]:
        print(f"{patient.name} pays UGX {patient.calculate_payable(20000):,}")

    print("--- Test 5: student with insufficient clearance is rejected ---")
    low_clearance = StudentPatient("Mukasa Peter", "P005", "S23B01/003", 30)
    try:
        low_clearance.calculate_payable(20000)
    except ValueError as error:
        print("Rejected:", error)
    print("Clearance after rejection:", low_clearance.tuition_clearance)

    print("--- Test 6: staff with a small balance pays the difference ---")
    small_staff = StaffPatient("Ms. Nambi", "P006", "Library", 5000)
    print(f"{small_staff.name} owes UGX {small_staff.calculate_payable(20000):,}")
    print(f"Benefit balance is still UGX {small_staff.benefit_balance:,}")

    print("--- Test 7: negative cost is rejected ---")
    try:
        visitor.calculate_payable(-500)
    except ValueError as error:
        print("Rejected:", error)

    print("--- Test 8: abstract Patient cannot be created directly ---")
    try:
        Patient("Nobody", "P999")
    except TypeError:
        print("Rejected: Patient is abstract and cannot be instantiated.")

    print("--- Test 9: wrong data types are rejected cleanly ---")
    try:
        StudentPatient("Ann Test", "P007", "S23B01/004", "abc")
    except ValueError as error:
        print("Rejected:", error)

    try:
        StaffPatient("Mr. Test", "P008", "Admin", -100)
    except ValueError as error:
        print("Rejected:", error)

    print("--- Test 10: empty reg_no and department are rejected ---")
    try:
        StudentPatient("Ann Test", "P009", "", 50)
    except ValueError as error:
        print("Rejected:", error)

    try:
        StaffPatient("Mr. Test", "P010", "   ", 1000)
    except ValueError as error:
        print("Rejected:", error)

    print("--- Test 11: patient ID is read-only ---")
    try:
        student.patient_id = "HACKED"
    except AttributeError:
        print("Rejected: patient ID cannot be changed.")
    print("ID is still:", student.patient_id)

    # ---------------- NEW in Step 6 ----------------
    print("--- Test 12: POLYMORPHISM with services - same call, different pricing ---")
    services = [
        TriageService(5000),
        PharmacyService("Paracetamol", 300, 20),
        LabTestService("Malaria Test", 8000),
    ]
    # One loop, three service types, ONE method name.
    for service in services:
        print(f"{service.service_name}: UGX {service.calculate_cost():,}")

    print("--- Test 13: invalid service data is rejected ---")
    try:
        PharmacyService("   ", 300, 5)
    except ValueError as error:
        print("Rejected:", error)

    try:
        PharmacyService("Amoxicillin", -50, 5)
    except ValueError as error:
        print("Rejected:", error)

    try:
        PharmacyService("Amoxicillin", 300, 0)
    except ValueError as error:
        print("Rejected:", error)

    print("--- Test 14: abstract MedicalService cannot be created directly ---")
    try:
        MedicalService("Nothing")
    except TypeError:
        print("Rejected: MedicalService is abstract and cannot be instantiated.")

    print("--- Test 15: BOTH hierarchies working together ---")
    # service.calculate_cost() gives the bill; patient.calculate_payable(bill)
    # gives what the patient pays. No isinstance checks anywhere.
    for service in services:
        bill = service.calculate_cost()
        print(f"{service.service_name}: {visitor.name} pays UGX "
              f"{visitor.calculate_payable(bill):,} | {small_staff.name} pays UGX "
              f"{small_staff.calculate_payable(bill):,}")
        