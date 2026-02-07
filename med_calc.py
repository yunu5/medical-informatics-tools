import datetime

class PediatricCalculator:
    """
    A professional-grade calculator for emergency pediatric medications.
    Demonstrates medical knowledge + Python proficiency.
    """
    
    def __init__(self, patient_name, weight_kg, age_years):
        self.patient_name = patient_name
        self.weight = weight_kg
        self.age = age_years
        self.timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")

    def get_epinephrine_dose(self):
        # Standard Cardiac Arrest Dose: 0.01 mg/kg (1:10,000)
        # Max dose 1mg
        dose = min(0.01 * self.weight, 1.0)
        return round(dose, 3)

    def get_amiodarone_dose(self):
        # Refractory VF/pVT: 5 mg/kg
        # Max dose 300mg
        dose = min(5.0 * self.weight, 300.0)
        return round(dose, 2)

    def get_maintenance_fluids(self):
        # 4-2-1 Rule
        if self.weight <= 10:
            rate = self.weight * 4
        elif self.weight <= 20:
            rate = 40 + (self.weight - 10) * 2
        else:
            rate = 60 + (self.weight - 20) * 1
        return rate

    def generate_report(self):
        report = f"""
==================================================
        EMERGENCY PEDIATRIC DOSAGE REPORT
==================================================
Patient: {self.patient_name}
Weight:  {self.weight} kg
Age:     {self.age} years
Time:    {self.timestamp}
--------------------------------------------------
MEDICATION             DOSE (mg/rate)
--------------------------------------------------
Epinephrine (1:10k)    {self.get_epinephrine_dose()} mg
Amiodarone             {self.get_amiodarone_dose()} mg
Maintenance Fluids     {self.get_maintenance_fluids()} mL/hr
--------------------------------------------------
*Disclaimer: Clinical tool for demonstration only.*
==================================================
        """
        return report

# --- Example Usage ---
if __name__ == "__main__":
    # Simulate a 15kg, 3-year old patient
    calc = PediatricCalculator(patient_name="Younis_Demo_Patient", weight_kg=15, age_years=3)
    print(calc.generate_report())
