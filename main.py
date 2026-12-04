from datetime import datetime, date, timedelta
from modules.model import init_db, Bed
from modules.hospital_manager import HospitalManager
from modules.analytics import PatientAnalyticsEngine


def run_demo():
    print("Initializing Smart Hospital Database...")
    SessionLocal = init_db("sqlite:///./smart_hospital.db")
    db = SessionLocal()

    manager = HospitalManager(db)
    analytics = PatientAnalyticsEngine(db)

    try:
        # 1. Add sample hospital beds if none exist yet
        if db.query(Bed).count() == 0:
            sample_beds = [
                Bed(ward_name="ICU", bed_number="ICU-101", daily_rate=500.0),
                Bed(ward_name="General", bed_number="GEN-201", daily_rate=150.0),
                Bed(ward_name="General", bed_number="GEN-202", daily_rate=150.0),
            ]
            db.add_all(sample_beds)
            db.commit()

        # 2. Register Doctor & Patient
        doctor = manager.register_doctor(
            email="dr.sokha@hospital.com",
            password_hash="hashed_secret_123",
            full_name="Dr. Sokha Chan",
            specialization="Cardiology",
            license_number="MED-98765",
            department="Cardiology",
            consultation_fee=60.0,
        )

        patient = manager.register_patient(
            email="dara.kim@example.com",
            password_hash="hashed_secret_456",
            full_name="Dara Kim",
            date_of_birth=date(1988, 5, 14),
            gender="Male",
            blood_group="O+",
            insurance_provider="National Health Care",
        )

        # 3. Record Vitals & Run AI Risk Assessment
        manager.record_vitals(
            patient_id=patient.id,
            vitals_data={
                "heart_rate": 105,
                "systolic_bp": 148,
                "diastolic_bp": 94,
                "temperature_c": 37.2,
                "spo2": 93.0,
                "blood_glucose": 190.0,
            },
        )

        risk = analytics.evaluate_patient_risk(patient.id)
        print(
            f"\n--- CLINICAL RISK ASSESSMENT ---\n"
            f"Patient: {patient.user.full_name}\n"
            f"Risk Score: {risk.readmission_risk_score} ({risk.clinical_risk_level.value.upper()})\n"
            f"Flags: {risk.flagged_condition}"
        )

        # 4. Print Hospital Vitals Stats & Export CSV
        stats = analytics.get_vitals_summary_stats()
        print("\n--- VITALS ANALYTICS SUMMARY ---")
        for k, v in stats.items():
            print(f"{k}: {v}")

        csv_file = analytics.export_analytics_report_csv()
        print(f"\nExported analytics report to: {csv_file}")

    except Exception as e:
        print(f"Error: {e}")
    finally:
        db.close()


if __name__ == "__main__":
    run_demo()
