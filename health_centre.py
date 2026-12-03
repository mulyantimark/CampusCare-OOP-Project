# =====================================================================
# health_centre.py - HealthCentre: the public interface of CampusCare.
# It registers patients, books consultations and keeps the records.
#
# AGGREGATION (Milestone 1): HealthCentre HOLDS patients (1 to 0..*),
# but patients are created outside it and could exist without it.
# =====================================================================

from patients import Patient
from consultation import Consultation


class HealthCentre:
    def __init__(self, name):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Health centre name must be non-empty text!")
        self._name = name.strip()
        # PRIVATE (name-mangled): outside code cannot reach these directly.
        # Abstraction: users see public methods, not how data is stored.
        self.__patients = {}          # patient_id -> Patient
        self.__consultations = {}     # consultation_id -> Consultation
        self.__next_number = 1        # used to create C001, C002, ...

    @property
    def name(self):
        return self._name

    # ---------------- Patients ----------------
    def register_patient(self, patient):
        if not isinstance(patient, Patient):
            raise ValueError("Only a valid patient can be registered!")
        # Validate BEFORE storing, so a rejected call changes nothing
        if patient.patient_id in self.__patients:
            raise ValueError(f"Patient ID {patient.patient_id} is already registered!")
        self.__patients[patient.patient_id] = patient

    def find_patient(self, patient_id):
        if patient_id not in self.__patients:
            raise ValueError(f"Unknown patient ID: {patient_id}")
        return self.__patients[patient_id]

    def list_patients(self):
        # Returns a COPY, so outside code cannot change our real registry
        return list(self.__patients.values())

    # ---------------- Consultations ----------------
    def book_consultation(self, patient_id, service, temperature, pulse, weight):
        patient = self.find_patient(patient_id)       # raises if unknown
        # If the vitals are invalid, Consultation raises and nothing is stored
        consultation = Consultation(patient, service, temperature, pulse, weight)
        consultation_id = f"C{self.__next_number:03d}"
        self.__next_number += 1                       # only after success
        self.__consultations[consultation_id] = consultation
        return consultation_id

    def find_consultation(self, consultation_id):
        if consultation_id not in self.__consultations:
            raise ValueError(f"Unknown consultation ID: {consultation_id}")
        return self.__consultations[consultation_id]

    def clear_consultation(self, consultation_id):
        # Delegates: the Consultation object owns the rules
        return self.find_consultation(consultation_id).clear()

    def complete_consultation(self, consultation_id, amount_paid):
        return self.find_consultation(consultation_id).complete(amount_paid)

    def list_consultations(self):
        return list(self.__consultations.values())

    def count_by_status(self, status):
        return sum(1 for c in self.__consultations.values() if c.status == status)
    