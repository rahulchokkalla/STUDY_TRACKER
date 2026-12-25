import tracker

def main():
    while True:
        print("\n--- Study Tracker ---")
        print("1. Log a study session")
        print("2. View total study time")
        print("3. Exit")
        
        choice = input("Choose an option (1-3): ")
        
        if choice == "1":
            subject = input("Enter subject name: ").strip().title()
            try:
                minutes = int(input("Enter minutes studied: "))
                if minutes <= 0:
                    print("Please enter a positive number.")
                    continue
                tracker.add_session(subject, minutes)
                print(f"Saved: {minutes} mins for {subject}!")
            except ValueError:
                print("Invalid input. Please enter a number for minutes.")
                
        elif choice == "2":
            summary, history = tracker.get_summary()
            if not summary:
                print("\nNo study sessions logged yet.")
            else:
                print("\n--- Total Time by Subject ---")
                for subject, total_mins in summary.items():
                    hours = total_mins / 60
                    print(f"- {subject}: {total_mins} mins ({hours:.1f} hrs)")
                    
        elif choice == "3":
            print("Keep up the good work. Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
