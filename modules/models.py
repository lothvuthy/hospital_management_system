class User:
    """Base class representing a system user."""

    def __init__(self, username: str, password: str, role: str):
        self.username = username
        self.password = password
        self.role = role

    def login(self, username: str, password: str) -> bool:
        return self.username == username and self.password == password


class Patient(User):
    """Child class representing a patient, inheriting from User."""

    def __init__(
        self,
        patient_id: str,
        username: str,
        password: str,
        full_name: str,
        age: int,
        gender: str,
        contact_number: str,
        medical_history: str = "None",
    ):
        super().__init__(username=username, password=password, role="patient")
        self.patient_id = patient_id
        self.full_name = full_name
        self.age = age
        self.gender = gender
        self.contact_number = contact_number
        self.medical_history = medical_history

    def to_dict(self) -> dict:
        return {
            "patient_id": self.patient_id,
            "username": self.username,
            "full_name": self.full_name,
            "age": self.age,
            "gender": self.gender,
            "contact_number": self.contact_number,
            "medical_history": self.medical_history,
        }


class Doctor(User):
    """Child class representing a doctor, inheriting from User."""

    def __init__(
        self,
        doctor_id: str,
        username: str,
        password: str,
        full_name: str,
        specialization: str,
        consultation_fee: float,
    ):
        super().__init__(username=username, password=password, role="doctor")
        self.doctor_id = doctor_id
        self.full_name = full_name
        self.specialization = specialization
        self.consultation_fee = float(consultation_fee)

    def to_dict(self) -> dict:
        return {
            "doctor_id": self.doctor_id,
            "username": self.username,
            "full_name": self.full_name,
            "specialization": self.specialization,
            "consultation_fee": self.consultation_fee,
        }