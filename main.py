from modules.hospital_manager import HospitalManager
from modules.billing import Billing
from modules.analytics import Analytics
from utils.exceptions import InvalidInputError, UserNotFoundError

manager = HospitalManager()
billing = Billing()
analytics = Analytics()

while True:
    print("\n--- SHMPAS Hospital System ---")
    print("1. Admin Menu")
    print("2. Staff Menu")
    print("3. Patient Menu")
    print("4. Exit")
    
    try:
        choice = input("Enter your choice (1-4): ")
        
        if choice == '1':
            print("--- Admin Portal ---")
            pass  # Call admin functions here
        elif choice == '2':
            print("--- Staff Portal ---")
            pass  # Call staff functions here
        elif choice == '3':
            print("--- Patient Portal ---")
            pass  # Call patient functions here
        elif choice == '4':
            print("Exiting system. Goodbye!")
            break
        else:
            raise InvalidInputError("Invalid choice! Please select between 1 and 4.")
            
    except InvalidInputError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
