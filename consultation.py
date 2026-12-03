# =====================================================================
# consultation.py - Consultation: one visit by one patient for one service.
# It controls its own lifecycle so illegal transitions are impossible
# (Milestone 5: data integrity).
#
#   PENDING --clear()--> CLEARED --complete()--> COMPLETED
#      |                    |
#      +--clear() fails-----+--complete() fails (benefit used up)--> REJECTED
# =====================================================================

from patients import Patient
from services import MedicalService
from vitals import MedicalVitals


class Consultation:
    # Status values kept in one place, so no typos elsewhere
    PENDING = "PENDING"
    CLEARED = "CLEARED"
    COMPLETED = "COMPLETED"
    REJECTED = "REJECTED"

    def __init__(self, patient, service, temperature, pulse, weight):
        # Validate the collaborators (their types), not their behaviour
        if not isinstance(patient, Patient):
            raise ValueError("A valid patient is required!")
        if not isinstance(service, MedicalService):
            raise ValueError("A valid medical service is required!")

        # ASSOCIATION: the consultation USES a patient and a service.
        self._patient = patient
        self._service = service


        # COMPOSITION: the consultation CREATES and OWNS its vitals.
        # Invalid vitals raise ValueError, so no Consultation is created at all.
        self._vitals = MedicalVitals(temperature, pulse, weight)

        self._status = self.PENDING
        self._cost = None              # NEW in Step 9: the full bill, set at clear()
        self._amount_due = None
        self._rejection_reason = None

    # --- ENCAPSULATION: read-only properties (getters only, NO setters) ---
    @property
    def patient(self):
        return self._patient

    @property
    def service(self):
        return self._service

    @property
    def vitals(self):
        return self._vitals

    @property
    def status(self):
        return self._status

    @property
    def amount_due(self):
        return self._amount_due

    @property

    def rejection_reason(self):
        return self._rejection_reason

    # Protected helper: blocks any transition that is not allowed
    def _require_status(self, required, action):
        if self._status != required:
            raise ValueError(
                f"Illegal transition: cannot {action} a consultation "
                f"that is {self._status}."
            )

    # --- PUBLIC INTERFACE: the only ways to change the status ---
    def clear(self):
        """PENDING -> CLEARED (or REJECTED). Returns True if cleared."""
        self._require_status(self.PENDING, "clear")
        try:
            # POLYMORPHISM: no type checks. Each service gives a cost,
            # and each patient type decides what it must pay.
            cost = self._service.calculate_cost()
            due = self._patient.calculate_payable(cost)
        except ValueError as error:
            self._status = self.REJECTED
            self._rejection_reason = str(error)
            return False
        self._cost = cost
        self._amount_due = due
        self._status = self.CLEARED
        return True

    def complete(self, amount_paid):
        """CLEARED -> COMPLETED (or REJECTED if the benefit ran out).
        Returns True if completed."""

        self._require_status(self.CLEARED, "complete")
        if isinstance(amount_paid, bool) or not isinstance(amount_paid, (int, float)):
            raise ValueError("Amount paid must be a number!")
        # No negative payments, no underpayment, no overpayment.
        if amount_paid != self._amount_due:
            raise ValueError(f"Payment must be exactly UGX {self._amount_due:,}!")

        # NEW in Step 9: the part of the bill the benefit covered.
        # POLYMORPHISM: StaffPatient reduces its balance; others do nothing.
        covered = self._cost - self._amount_due
        try:
            self._patient.apply_benefit(covered)
        except ValueError as error:
            # Benefit was used elsewhere since clearance: reject safely.
            # apply_benefit changed nothing before raising.
            self._status = self.REJECTED
            self._rejection_reason = str(error)
            return False

        self._status = self.COMPLETED
        return True