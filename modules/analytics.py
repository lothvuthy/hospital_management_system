import os
import numpy as np
import pandas as pd


class Analytics:
    """Analyzes hospital patient and billing data using Pandas and NumPy."""

    def __init__(self, data_dir: str = "data"):
        self.data_dir = data_dir
        self.patients_file = os.path.join(self.data_dir, "patients.csv")
        self.invoices_file = os.path.join(self.data_dir, "invoices.csv")

    def generate_reports(self):
        print("\n=== SHMPAS Analytics Report ===")

        if os.path.exists(self.patients_file):
            df_patients = pd.read_csv(self.patients_file)
            if not df_patients.empty:
                ages = df_patients["age"].to_numpy(dtype=float)
                print(f"Total Registered Patients : {len(df_patients)}")
                print(f"Average Patient Age       : {np.mean(ages):.1f}")
                print(f"Min / Max Patient Age     : {np.min(ages):.0f} / {np.max(ages):.0f}")
            else:
                print("Total Registered Patients : 0")
        else:
            print("Patients dataset not found yet.")

        if os.path.exists(self.invoices_file):
            df_invoices = pd.read_csv(self.invoices_file)
            if not df_invoices.empty:
                amounts = df_invoices["total_amount"].to_numpy(dtype=float)
                print(f"Total Invoices Issued     : {len(df_invoices)}")
                print(f"Total Revenue             : ${np.sum(amounts):.2f}")
                print(f"Average Invoice Amount    : ${np.mean(amounts):.2f}")
                paid_total = df_invoices.loc[df_invoices["status"] == "PAID", "total_amount"].sum()
                unpaid_total = df_invoices.loc[df_invoices["status"] == "UNPAID", "total_amount"].sum()
                print(f"Paid / Unpaid Revenue     : ${paid_total:.2f} / ${unpaid_total:.2f}")
            else:
                print("Total Invoices Issued     : 0")
        else:
            print("Invoices dataset not found yet.")