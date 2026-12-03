# =====================================================================
# vitals.py - MedicalVitals: the measurements taken during a consultation.
# These are COMPOSED inside a Consultation (Milestone 1: composition).
# ASSUMPTION (ours): the ranges below are sensible limits for validation.
# =====================================================================


class MedicalVitals:
    def __init__(self, temperature, pulse, weight):
        # Assigning through self.xxx runs each setter, so validation applies from day one
        self.temperature = temperature
        self.pulse = pulse
        self.weight = weight

    # Protected helper: one range check reused by all three setters (CODE REUSE)
    @staticmethod
    def _in_range(value, low, high, field_name):
        # bool is excluded because Python treats True as the number 1
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(f"{field_name} must be a number!")
        if not (low <= value <= high):
            raise ValueError(f"{field_name} must be between {low} and {high}!")
        return value

    @property
    def temperature(self):          # body temperature in degrees Celsius
        return self._temperature

    @temperature.setter
    def temperature(self, value):
        self._temperature = self._in_range(value, 30, 45, "Temperature")


    @property
    def pulse(self):                # heart rate in beats per minute
        return self._pulse

    @pulse.setter
    def pulse(self, value):
        self._pulse = self._in_range(value, 30, 220, "Pulse")

    @property
    def weight(self):               # body weight in kilograms
        return self._weight

    @weight.setter
    def weight(self, value):
        self._weight = self._in_range(value, 1, 300, "Weight")