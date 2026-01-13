class Patient:
    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender

    def __str__(self):
        return f"Patient: {self.name}, Age: {self.age}, Gender: {self.gender}"
class Doctor:
    def __init__(self, name, specialization):
        self.name = name
        self.specialization = specialization

    def __str__(self):
        return f"Dr. {self.name} ({self.specialization})"
class AppointmentManager:
    def __init__(self):
        self.patients = []
        self.doctors = []
        self.appointments = []

    def add_patient(self):
        name = input("Enter patient name: ")
        age = int(input("Enter age: "))
        gender = input("Enter gender: ")
        patient = Patient(name, age, gender)
        self.patients.append(patient)
        print("Patient added successfully!\n")

    def add_doctor(self):
        name = input("Enter doctor name: ")
        specialization = input("Enter specialization: ")
        doctor = Doctor(name, specialization)
        self.doctors.append(doctor)
        print("Doctor added successfully!\n")

    def book_appointment(self):
        if not self.patients or not self.doctors:
            print("Please add at least one doctor and one patient first!\n")
            return
        
        print("\nAvailable Patients:")
        for i, p in enumerate(self.patients):
            print(f"{i+1}. {p.name}")

        p_choice = int(input("Select patient number: ")) - 1
        patient = self.patients[p_choice]

        print("\nAvailable Doctors:")
        for i, d in enumerate(self.doctors):
            print(f"{i+1}. {d.name} ({d.specialization})")

        d_choice = int(input("Select doctor number: ")) - 1
        doctor = self.doctors[d_choice]

        date = input("Enter appointment date (e.g. 2025-11-05): ")
        time = input("Enter time (e.g. 10:30 AM): ")

        self.appointments.append((patient, doctor, date, time))
        print("Appointment booked successfully!\n")

    def view_appointments(self):
        if not self.appointments:
            print("No appointments found.\n")
            return

        print("\n--- All Appointments ---")
        for i, (p, d, date, time) in enumerate(self.appointments):
            print(f"{i+1}. {date} at {time} - {p.name} with Dr. {d.name} ({d.specialization})")
        print()
def main():
    manager = AppointmentManager()
    
    while True:
        print("=== Hospital Appointment Manager ===")
        print("1. Add Patient")
        print("2. Add Doctor")
        print("3. Book Appointment")
        print("4. View Appointments")
        print("5. Exit")
        
        choice = input("Enter choice: ")
        
        if choice == '1':
            manager.add_patient()
        elif choice == '2':
            manager.add_doctor()
        elif choice == '3':
            manager.book_appointment()
        elif choice == '4':
            manager.view_appointments()
        elif choice == '5':
            print("Exiting program.")
            break
        else:
            print("Invalid choice! Try again.\n")

if __name__ == "__main__":
    main()
