
"""Patient class: stores patient information."""
class Patient:
    def __init__(self, patient_id, name):
        self.patient_id = patient_id
        self.name = name


"""Doctor class: stores doctor information."""
class Doctor:
    def __init__(self, doctor_id, specialization):
        self.doctor_id = doctor_id
        self.specialization = specialization


"""Appointment class: connects a patient and a doctor."""
class Appointment:
    def __init__(self, patient, doctor, date, time):
        # Store Patient and Doctor objects
        self.patient = patient
        self.doctor = doctor

        # Store appointment date and time
        self.date = date
        self.time = time

    def show_appointment(self):
        """Display appointment information."""
        print("\n===== APPOINTMENT DETAILS =====")

        print("Patient ID:", self.patient.patient_id)
        print("Patient Name:", self.patient.name)

        print("Doctor ID:", self.doctor.doctor_id)
        print("Specialization:", self.doctor.specialization)

        print("Date:", self.date)
        print("Time:", self.time)


"""Hospital class: manages multiple appointments."""
class Hospital:
    def __init__(self, name):
        self.name = name

        # Create an empty list for Appointment objects
        self.appointments = []

    def book_appointment(self, patient, doctor, date, time):
        """Create and store a new Appointment object."""

        # Create an Appointment object
        appointment = Appointment(patient, doctor, date, time)

        # Add appointment to the hospital
        self.appointments.append(appointment)

        print(f"Appointment booked for {patient.name}.")

        # Return the Appointment object
        return appointment

    def cancel_appointment(self, appointment):
        """Remove an appointment from the hospital."""

        if appointment in self.appointments:
            self.appointments.remove(appointment)
            print("Appointment cancelled successfully.")
        else:
            print("Appointment not found.")

    def show_all_appointments(self):
        """Display all hospital appointments."""

        print(f"\n===== {self.name} =====")

        if not self.appointments:
            print("No appointments available.")
            return

        for appointment in self.appointments:
            appointment.show_appointment()


# 1. Create Patient objects
p1 = Patient("P001", "Dara")
p2 = Patient("P002", "Sokha")


# 2. Create Doctor objects
d1 = Doctor("D001", "Cardiology")
d2 = Doctor("D002", "Pediatrics")


# 3. Create a Hospital object
hospital = Hospital("ITC General Hospital")


# 4. Book appointments
appointment1 = hospital.book_appointment(
    p1, d1, "2026-12-15", "09:00 AM"
)

appointment2 = hospital.book_appointment(
    p2, d2, "2026-12-16", "10:30 AM"
)


# 5. Display all appointments
hospital.show_all_appointments()


# 6. Cancel an appointment
hospital.cancel_appointment(appointment1)


# 7. Display appointments again
hospital.show_all_appointments()