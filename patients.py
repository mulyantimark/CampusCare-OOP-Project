# =====================================================================
# patients.py - the PATIENT hierarchy of CampusCare
# Abstract base class Patient + three specialised subclasses.
#
# PROJECT ASSUMPTIONS (our own, not official policy of any institution):
#   - Students with tuition clearance >= 50% pay UGX 0 for services.
#   - Staff are covered until their benefit balance runs out, then pay the difference.
#   - Visitors pay the full cost.
# =====================================================================

from abc import ABC, abstractmethod


# ---------------------------------------------------------------------
# ABSTRACTION (Milestone 2 and 4): Patient is an ABSTRACT BASE CLASS.
# It defines what EVERY patient must be able to do (calculate_payable)
# but not HOW. You cannot create a plain Patient object.
# ---------------------------------------------------------------------
class Patient(ABC):
    def __init__(self, name, patient_id):
        # self.name goes through the setter below, so validation runs on day one.
        self.name = name
        # The ID is validated ONCE here and has no setter, so it is read-only.
        self._patient_id = self._clean_text(patient_id, "Patient ID")

    # --- Shared validation helpers (CODE REUSE, Milestone 3) ---
    @staticmethod
    def _clean_text(value, field_name):
        # Must be real text, and not empty or only spaces
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{field_name} must be non-empty text!")
        return value.strip()

    @staticmethod
    def _clean_number(value, field_name):
        # Must be a real number. bool is excluded because Python treats True as 1.
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(f"{field_name} must be a number!")
        return value

    # --- ENCAPSULATION: _name is protected; access goes through a property ---
    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        self._name = self._clean_text(value, "Patient name")

    # Read-only property: only a getter, NO setter.
    @property
    def patient_id(self):
        return self._patient_id

    def _validate_cost(self, cost):
        self._clean_number(cost, "Cost")
        if cost < 0:
            raise ValueError("Cost cannot be negative!")
        return cost

    # POLYMORPHISM (Milestone 4): the shared interface every subclass must override.
    # It returns the amount the patient must PAY. It never changes any balance.
    @abstractmethod
    def calculate_payable(self, cost):
        pass

    # NEW in Step 9 ---------------------------------------------------------
    # POLYMORPHISM (hook method): called when a consultation completes.
    # The DEFAULT does nothing, because most patients have no balance to reduce.
    # Subclasses that DO have a balance override it (see StaffPatient).
    def apply_benefit(self, covered):
        pass


# --- INHERITANCE (Milestone 3): three specialised patient types ---

class StudentPatient(Patient):
    # ASSUMPTION: minimum tuition clearance (%) for free treatment
    MIN_CLEARANCE = 50

    def __init__(self, name, patient_id, reg_no, tuition_clearance):
        # super() reuses Patient's validation instead of rewriting it
        super().__init__(name, patient_id)
        self.reg_no = reg_no                          # runs the reg_no setter
        self.tuition_clearance = tuition_clearance    # runs the clearance setter

    @property
    def reg_no(self):
        return self._reg_no

    @reg_no.setter
    def reg_no(self, value):
        self._reg_no = self._clean_text(value, "Registration number")

    @property
    def tuition_clearance(self):
        return self._tuition_clearance

    @tuition_clearance.setter
    def tuition_clearance(self, value):
        # Step 1: must be a number. Step 2: must be a valid percentage.
        value = self._clean_number(value, "Tuition clearance")
        if not (0 <= value <= 100):
            raise ValueError("Tuition clearance must be between 0 and 100!")
        self._tuition_clearance = value

    # METHOD OVERRIDING: the student's own version of the payment rule
    def calculate_payable(self, cost):
        self._validate_cost(cost)
        if self.tuition_clearance >= self.MIN_CLEARANCE:
            return 0   # covered: UGX 0 out of pocket
        # Not enough clearance: REJECT. Nothing about the student is changed.
        raise ValueError(
            f"Clearance denied: {self.name} has {self.tuition_clearance}% "
            f"tuition clearance (minimum is {self.MIN_CLEARANCE}%)."
        )


class StaffPatient(Patient):
    def __init__(self, name, patient_id, department, benefit_balance):
        super().__init__(name, patient_id)
        self.department = department                  # runs the department setter
        self.benefit_balance = benefit_balance        # runs the balance setter

    @property
    def department(self):
        return self._department

    @department.setter
    def department(self, value):
        self._department = self._clean_text(value, "Department")

    @property
    def benefit_balance(self):
        return self._benefit_balance

    @benefit_balance.setter
    def benefit_balance(self, value):
        value = self._clean_number(value, "Staff benefit balance")
        if value < 0:
            raise ValueError("Staff benefit balance cannot be negative!")
        self._benefit_balance = value

    # METHOD OVERRIDING: the staff version of the payment rule
    def calculate_payable(self, cost):
        self._validate_cost(cost)
        covered = min(cost, self.benefit_balance)   # benefit covers up to the balance
        return cost - covered                       # staff pays only the remainder

    # NEW in Step 9: METHOD OVERRIDING - staff really use up their benefit.
    # All checks come BEFORE the balance is changed, so a refusal changes nothing.
    def apply_benefit(self, covered):
        covered = self._clean_number(covered, "Benefit amount")
        if covered < 0:
            raise ValueError("Benefit amount cannot be negative!")
        if covered > self.benefit_balance:
            raise ValueError(
                f"Benefit no longer available: UGX {covered:,} needed "
                f"but only UGX {self.benefit_balance:,} left."
            )
        self.benefit_balance = self.benefit_balance - covered


class VisitorPatient(Patient):
    def __init__(self, name, patient_id):
        # Visitors only have a name and ID. They pay cash.
        super().__init__(name, patient_id)

    # METHOD OVERRIDING: the visitor version of the payment rule
    def calculate_payable(self, cost):
        self._validate_cost(cost)
        return cost   # full fee-for-service