from case_manager import register_case,search_case
from evidence_manager import register_evidence,search_evidence,verify_evidence
from custody_manager import record_custody,generate_report

def main():
    while True:
        print("\n===== DIGITAL EVIDENCE REGISTER =====")
        print("1. Register New Case")
        print("2. Register Evidence")
        print("3. Record Custody Transfer")
        print("4. Search Records")
        print("5. Verify Evidence Integrity")
        print("6. Generate Custody Report")
        print("7. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            register_case()
        elif choice=="2":
            register_evidence()
        elif choice=="3":
            record_custody()
        elif choice=="4":
            print("\n1. Search Case ")
            print("2. Search Evidence ")
            ch=input("Enter your choice:")
            if ch=="1":
                search_case()
            elif ch=="2":
                search_evidence()
            else :
                print("Invalid search option.")
        elif choice=="5":
            verify_evidence()
        elif choice=="6":
            generate_report()
        elif choice == "7":
            print("Thank you! Goodbye.")
            break
        else:
            print("This feature is not available yet.")


if __name__ == "__main__":
    main()
