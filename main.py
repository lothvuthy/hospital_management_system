from modules.hospital_manager import HospitalManager
from modules.billing import Billing
from modules.analytics import Analytics
from utils.exceptions import InvalidInputError, UserNotFoundError, DuplicateDataError

manager = HospitalManager()
billing = Billing()
analytics = Analytics()

while True:
    print("\n========================================")
    print("   SHMPAS - HOSPITAL MANAGEMENT SYSTEM  ")
    print("========================================")
    print("1. Admin Portal (Analytics & Reports)")
    print("2. Staff Portal (Patient & Doctor Management)")
    print("3. Patient Portal (Billing & Payments)")
    print("4. Exit System")

    try:
        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            while True:
                print("\n--- Admin Analytics Portal ---")
                print("1. View Revenue & Patient Statistics")
                print("2. Back to Main Menu")
                sub_choice = input("Select option (1-2): ").strip()

                if sub_choice == "1":
                    analytics.generate_reports()
                elif sub_choice == "2":
                    break
                else:
                    raise InvalidInputError("Invalid option in Admin Portal.")

        elif choice == "2":
            while True:
                print("\n--- Staff Management Portal ---")
                print("1. Register New Patient")
                print("2. Search Patient Information")
                print("3. Register New Doctor")
                print("4. Back to Main Menu")
                sub_choice = input("Select option (1-4): ").strip()

                if sub_choice == "1":
                    name = input("Enter patient full name: ")
                    age = int(input("Enter patient age: "))
                    gender = input("Enter patient gender: ")
                    contact = input("Enter contact number: ")
                    history = input("Enter medical history (or press Enter for None): ")
                    patient = manager.add_patient(name, age, gender, contact, history)
                    print(f"Patient registered: [{patient.patient_id}] {patient.full_name}")

                elif sub_choice == "2":
                    query = input("Enter patient name or ID to search: ")
                    patient = manager.search_patient(query)
                    print(
                        f"Found: [{patient.patient_id}] {patient.full_name} | "
                        f"Age: {patient.age} | Gender: {patient.gender} | "
                        f"Contact: {patient.contact_number} | History: {patient.medical_history}"
                    )

                elif sub_choice == "3":
                    name = input("Enter doctor full name: ")
                    spec = input("Enter specialization: ")
                    fee = float(input("Enter consultation fee: "))
                    doctor = manager.register_doctor(name, spec, fee)
                    print(
                        f"Doctor registered: [{doctor.doctor_id}] {doctor.full_name} "
                        f"({doctor.specialization}) - Fee: ${doctor.consultation_fee:.2f}"
                    )

                elif sub_choice == "4":
                    break
                else:
                    raise InvalidInputError("Invalid option in Staff Portal.")

        elif choice == "3":
            while True:
                print("\n--- Patient Billing Portal ---")
                print("1. Calculate & Generate Invoice")
                print("2. Back to Main Menu")
                sub_choice = input("Select option (1-2): ").strip()

                if sub_choice == "1":
                    patient_name = input("Enter patient full name: ")
                    manager.search_patient(patient_name)
                    doctor_name = input("Enter doctor name or ID (or leave blank for $0): ").strip()
                    consult_fee = manager.get_doctor_fee(doctor_name) if doctor_name else 0.0
                    services_fee = float(input("Enter medical services fee: "))
                    medication_fee = float(input("Enter medication fee: "))
                    paid_input = input("Is it paid? (y/n): ").strip().lower()
                    paid = paid_input in ("y", "yes", "1", "true")

                    invoice = billing.generate_invoice(
                        patient_name=patient_name,
                        consultation_fee=consult_fee,
                        services_fee=services_fee,
                        medication_fee=medication_fee,
                        paid=paid,
                    )
                    print("\n--- Invoice Generated ---")
                    for k, v in invoice.items():
                        print(f"{k}: {v}")

                elif sub_choice == "2":
                    break
                else:
                    raise InvalidInputError("Invalid option in Patient Portal.")

        elif choice == "4":
            print("Exiting SHMPAS system. Goodbye!")
            break
        else:
            raise InvalidInputError("Invalid choice! Please select between 1 and 4.")

    except (InvalidInputError, UserNotFoundError, DuplicateDataError) as e:
        print(f"[System Notice]: {e}")
    except ValueError:
        print("[Input Error]: Please enter valid numbers where required.")
    except Exception as e:
        print(f"[Unexpected Error]: {e}")