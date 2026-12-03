# =====================================================================
# services.py - the MEDICAL SERVICE hierarchy of CampusCare
# Abstract base class MedicalService + three specialised subclasses.
# Each subclass has its OWN pricing rule (Milestone 4: polymorphism).
#
# ASSUMPTION (ours, not official policy): sample handling for a lab
# test costs UGX 2,000.
# =====================================================================

from abc import ABC, abstractmethod


# ---------------------------------------------------------------------
# ABSTRACTION: MedicalService is abstract. It promises that every service
# can calculate its own cost, but each service decides HOW.
# ---------------------------------------------------------------------
class MedicalService(ABC):
    def __init__(self, service_name):
        self.service_name = service_name    # runs the setter below

    # ENCAPSULATION: protected attribute + property with validation
    @property
    def service_name(self):
        return self._service_name

    @service_name.setter
    def service_name(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Service name must be non-empty text!")
        self._service_name = value.strip()

    # Protected helper reused by all subclasses (CODE REUSE).
    # Money values must be real numbers greater than zero.
    @staticmethod
    def _positive_number(value, field_name):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(f"{field_name} must be a number!")
        if value <= 0:
            raise ValueError(f"{field_name} must be greater than zero!")
        return value

    # POLYMORPHISM: the shared interface. Returns the total cost (UGX).
    @abstractmethod
    def calculate_cost(self):
        pass


class TriageService(MedicalService):
    # Pricing rule 1: a single fixed fee
    def __init__(self, consultation_fee):
        super().__init__("Triage")
        self.consultation_fee = consultation_fee

    @property
    def consultation_fee(self):
        return self._consultation_fee

    @consultation_fee.setter
    def consultation_fee(self, value):
        self._consultation_fee = self._positive_number(value, "Consultation fee")

    def calculate_cost(self):               # METHOD OVERRIDING
        return self.consultation_fee


class PharmacyService(MedicalService):
    # Pricing rule 2: unit price multiplied by quantity
    def __init__(self, drug_name, unit_price, quantity):
        super().__init__(drug_name)         # the drug name is the service name
        self.unit_price = unit_price
        self.quantity = quantity

    @property
    def unit_price(self):
        return self._unit_price

    @unit_price.setter
    def unit_price(self, value):
        self._unit_price = self._positive_number(value, "Unit price")

    @property
    def quantity(self):
        return self._quantity

    @quantity.setter
    def quantity(self, value):
        # Quantity must be a WHOLE number greater than zero (you can't dispense 2.5 tablets)
        if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
            raise ValueError("Quantity must be a whole number greater than zero!")
        self._quantity = value

    def calculate_cost(self):               # METHOD OVERRIDING
        return self.unit_price * self.quantity


class LabTestService(MedicalService):
    # Pricing rule 3: test fee PLUS a fixed sample-handling fee
    SAMPLE_HANDLING_FEE = 2000

    def __init__(self, test_name, test_fee):
        super().__init__(test_name)
        self.test_fee = test_fee

    @property
    def test_fee(self):
        return self._test_fee

    @test_fee.setter
    def test_fee(self, value):
        self._test_fee = self._positive_number(value, "Test fee")

    def calculate_cost(self):               # METHOD OVERRIDING
        return self.test_fee + self.SAMPLE_HANDLING_FEE