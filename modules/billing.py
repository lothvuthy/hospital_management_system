import csv
import os
from datetime import datetime
from utils.exceptions import InvalidInputError


class Billing:
    """Handles consultation/medication fee calculations and invoice records."""

    def __init__(self, data_dir: str = "data"):
        self.data_dir = data_dir
        os.makedirs(self.data_dir, exist_ok=True)
        self.invoices_file = os.path.join(self.data_dir, "invoices.csv")
        self._init_file()

    def _init_file(self):
        if not os.path.exists(self.invoices_file):
            with open(self.invoices_file, mode="w", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(
                    f,
                    fieldnames=[
                        "timestamp",
                        "patient_name",
                        "consultation_fee",
                        "services_fee",
                        "medication_fee",
                        "total_amount",
                        "status",
                    ],
                )
                writer.writeheader()

    def generate_invoice(
        self,
        patient_name: str,
        consultation_fee: float,
        services_fee: float,
        medication_fee: float,
        paid: bool = True,
    ) -> dict:
        if not patient_name.strip():
            raise InvalidInputError("Patient name is required for billing.")
        if consultation_fee < 0 or services_fee < 0 or medication_fee < 0:
            raise InvalidInputError("Fees cannot be negative.")

        total = round(float(consultation_fee) + float(services_fee) + float(medication_fee), 2)
        status = "PAID" if paid else "UNPAID"
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        record = {
            "timestamp": timestamp,
            "patient_name": patient_name.strip(),
            "consultation_fee": float(consultation_fee),
            "services_fee": float(services_fee),
            "medication_fee": float(medication_fee),
            "total_amount": total,
            "status": status,
        }

        with open(self.invoices_file, mode="a", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(record.keys()))
            writer.writerow(record)

        return record