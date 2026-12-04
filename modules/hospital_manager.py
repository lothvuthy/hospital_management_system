import csv
import os
from modules.models import Patient, Doctor
from utils.exceptions import InvalidInputError, UserNotFoundError, DuplicateDataError


class HospitalManager:
    """Manages patients, doctors, and CSV persistence in the data/ folder."""

    def __init__(self, data_dir: str = "data"):
        self.data_dir = data_dir
        os.makedirs(self.data_dir, exist_ok=True)
        self.patients_file = os.path.join(self.data_dir, "patients.csv")
        self.doctors_file = os.path.join(self.data_dir, "doctors.csv")
        self._init_files()
        self.patients: list[Patient] = self._load_patients()
        self.doctors: list[Doctor] = self._load_doctors()

    def _init_files(self):
        if not os.path.exists(self.patients_file):
            with open(self.patients_file, mode="w", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(
                    f,
                    fieldnames=[
                        "patient_id",
                        "username",
                        "full_name",
                        "age",
                        "gender",
                        "contact_number",
                        "medical_history",
                    ],
                )
                writer.writeheader()

        if not os.path.exists(self.doctors_file):
            with open(self.doctors_file, mode="w", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(
                    f,
                    fieldnames=[
                        "doctor_id",
                        "username",
                        "full_name",
                        "specialization",
                        "consultation_fee",
                    ],
                )
                writer.writeheader()

    def _load_patients(self) -> list[Patient]:
        loaded = []
        with open(self.patients_file, mode="r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                loaded.append(
                    Patient(
                        patient_id=row["patient_id"],
                        username=row["username"],
                        password="",
                        full_name=row["full_name"],
                        age=int(row["age"]),
                        gender=row["gender"],
                        contact_number=row["contact_number"],
                        medical_history=row.get("medical_history", "None"),
                    )
                )
        return loaded

    def _load_doctors(self) -> list[Doctor]:
        loaded = []
        with open(self.doctors_file, mode="r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                loaded.append(
                    Doctor(
                        doctor_id=row["doctor_id"],
                        username=row["username"],
                        password="",
                        full_name=row["full_name"],
                        specialization=row["specialization"],
                        consultation_fee=float(row["consultation_fee"]),
                    )
                )
        return loaded

    def _save_patients(self):
        with open(self.patients_file, mode="w", newline="", encoding="utf-8") as f:
            fieldnames = [
                "patient_id",
                "username",
                "full_name",
                "age",
                "gender",
                "contact_number",
                "medical_history",
            ]
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            for p in self.patients:
                writer.writerow(p.to_dict())

    def _save_doctors(self):
        with open(self.doctors_file, mode="w", newline="", encoding="utf-8") as f:
            fieldnames = [
                "doctor_id",
                "username",
                "full_name",
                "specialization",
                "consultation_fee",
            ]
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            for d in self.doctors:
                writer.writerow(d.to_dict())

    def add_patient(
        self,
        full_name: str,
        age: int,
        gender: str,
        contact_number: str,
        medical_history: str = "None",
    ) -> Patient:
        if not full_name.strip():
            raise InvalidInputError("Patient full name cannot be empty.")
        if age <= 0 or age > 130:
            raise InvalidInputError("Age must be between 1 and 130.")

        for p in self.patients:
            if p.full_name.lower() == full_name.strip().lower() and p.contact_number == contact_number:
                raise DuplicateDataError("Patient with this name and contact already exists.")

        patient_id = f"P-{len(self.patients) + 1:04d}"
        username = full_name.strip().lower().replace(" ", "_")
        patient = Patient(
            patient_id=patient_id,
            username=username,
            password="changeme",
            full_name=full_name.strip(),
            age=age,
            gender=gender.strip(),
            contact_number=contact_number.strip(),
            medical_history=medical_history.strip() or "None",
        )
        self.patients.append(patient)
        self._save_patients()
        return patient

    def search_patient(self, name: str) -> Patient:
        for p in self.patients:
            if p.full_name.lower() == name.strip().lower() or p.patient_id.lower() == name.strip().lower():
                return p
        raise UserNotFoundError(f"Patient '{name}' not found.")

    def register_doctor(
        self, full_name: str, specialization: str, consultation_fee: float
    ) -> Doctor:
        if not full_name.strip() or not specialization.strip():
            raise InvalidInputError("Doctor name and specialization are required.")
        if consultation_fee < 0:
            raise InvalidInputError("Consultation fee cannot be negative.")

        doctor_id = f"D-{len(self.doctors) + 1:04d}"
        username = full_name.strip().lower().replace(" ", "_")
        doctor = Doctor(
            doctor_id=doctor_id,
            username=username,
            password="changeme",
            full_name=full_name.strip(),
            specialization=specialization.strip(),
            consultation_fee=float(consultation_fee),
        )
        self.doctors.append(doctor)
        self._save_doctors()
        return doctor

    def get_doctor_fee(self, doctor_name: str) -> float:
        for d in self.doctors:
            if d.full_name.lower() == doctor_name.strip().lower() or d.doctor_id.lower() == doctor_name.strip().lower():
                return d.consultation_fee
        raise UserNotFoundError(f"Doctor '{doctor_name}' not found.")