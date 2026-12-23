
import csv
import json
from datetime import datetime, date

# -------------------- DATA STORAGE --------------------

pets = {}
appointments = {}
treatments = []
vaccinations = []

# -------------------- A. PET REGISTRATION --------------------

def register_pet():
    pet_id = input("Enter Pet ID: ")

    if pet_id in pets:
        print("Pet ID already exists!")
        return

    pets[pet_id] = {
        "name": input("Pet Name: "),
        "animal": input("Animal Type: "),
        "breed": input("Breed: "),
        "age": input("Age: "),
        "owner": input("Owner Name: ")
    }

    print("Pet registered successfully!")


def display_pets():
    if not pets:
        print("No pets registered.")
        return

    for pid, p in pets.items():
        print("\nPet ID:", pid)
        print("Name:", p["name"])
        print("Animal:", p["animal"])
        print("Breed:", p["breed"])
        print("Age:", p["age"])
        print("Owner:", p["owner"])


def search_pet():
    key = input("Enter Pet ID or Name: ").lower()

    found = False
    for pid, p in pets.items():
        if pid.lower() == key or p["name"].lower() == key:
            print(pid, p)
            found = True

    if not found:
        print("Pet not found.")


def update_pet():
    pid = input("Enter Pet ID to update: ")

    if pid in pets:
        print("1. Name\n2. Animal Type\n3. Breed\n4. Age\n5. Owner")
        choice = input("Select field: ")

        fields = {
            "1": "name",
            "2": "animal",
            "3": "breed",
            "4": "age",
            "5": "owner"
        }

        if choice in fields:
            pets[pid][fields[choice]] = input("Enter new value: ")
            print("Pet updated!")
        else:
            print("Invalid choice.")
    else:
        print("Pet not found.")


def delete_pet():
    pid = input("Enter Pet ID to delete: ")

    if pid in pets:
        del pets[pid]
        print("Pet deleted!")
    else:
        print("Pet not found.")


def owner_details():
    owner = input("Enter Owner Name: ").lower()

    for pid, p in pets.items():
        if p["owner"].lower() == owner:
            print(pid, p)


# -------------------- B. APPOINTMENT MANAGEMENT --------------------

def schedule_appointment():
    aid = input("Appointment ID: ")

    if aid in appointments:
        print("Appointment ID already exists!")
        return

    pid = input("Pet ID: ")

    if pid not in pets:
        print("Pet not registered!")
        return

    doctor = input("Doctor Name: ")
    ap_date = input("Date (YYYY-MM-DD): ")
    ap_time = input("Time (HH:MM): ")

    try:
        datetime.strptime(ap_date, "%Y-%m-%d")
        datetime.strptime(ap_time, "%H:%M")
    except ValueError:
        print("Invalid date or time format!")
        return

    for a in appointments.values():
        if (a["doctor"].lower() == doctor.lower()
            and a["date"] == ap_date
            and a["time"] == ap_time
            and a["status"] != "Cancelled"):
            print("Doctor already has an appointment at this time!")
            return

    appointments[aid] = {
        "pet_id": pid,
        "doctor": doctor,
        "date": ap_date,
        "time": ap_time,
        "status": "Scheduled"
    }

    print("Appointment scheduled!")


def record_treatment():
    aid = input("Enter Appointment ID: ")

    if aid not in appointments:
        print("Appointment not found!")
        return

    diagnosis = input("Enter Diagnosis: ")
    category = input("Treatment Category: ")
    medicine = input("Medicine Name: ")

    try:
        charge = float(input("Treatment Charges: "))
        if charge < 0:
            print("Charge cannot be negative!")
            return
    except ValueError:
        print("Enter a valid charge!")
        return

    treatments.append({
        "appointment_id": aid,
        "pet_id": appointments[aid]["pet_id"],
        "diagnosis": diagnosis,
        "category": category,
        "medicine": medicine,
        "charge": charge
    })

    print("Treatment recorded!")


def update_appointment():
    aid = input("Enter Appointment ID: ")

    if aid in appointments:
        print("1. Scheduled\n2. Completed\n3. Cancelled")
        choice = input("Enter status: ")

        status = {
            "1": "Scheduled",
            "2": "Completed",
            "3": "Cancelled"
        }

        if choice in status:
            appointments[aid]["status"] = status[choice]
            print("Status updated!")
        else:
            print("Invalid choice.")
    else:
        print("Appointment not found!")


def medical_history():
    pid = input("Enter Pet ID: ")

    if pid not in pets:
        print("Pet not found!")
        return

    print("\nMedical History of", pets[pid]["name"])

    for t in treatments:
        if t["pet_id"] == pid:
            print(t)


# -------------------- VACCINATION MANAGEMENT --------------------

def add_vaccination():
    pid = input("Enter Pet ID: ")

    if pid not in pets:
        print("Pet not found!")
        return

    vaccine = input("Vaccine Name: ")
    due_date = input("Next Vaccination Date (YYYY-MM-DD): ")

    try:
        datetime.strptime(due_date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date!")
        return

    vaccinations.append({
        "pet_id": pid,
        "vaccine": vaccine,
        "due_date": due_date
    })

    print("Vaccination record added!")


def due_vaccinations():
    today = date.today()

    print("\nPets Due for Vaccination:")

    found = False

    for v in vaccinations:
        due = datetime.strptime(
            v["due_date"], "%Y-%m-%d"
        ).date()

        if due <= today:
            print(
                pets[v["pet_id"]]["name"],
                "-",
                v["vaccine"],
                "-",
                v["due_date"]
            )
            found = True

    if not found:
        print("No vaccinations currently due.")


# -------------------- C. CLINIC ANALYTICS --------------------

def clinic_analytics():

    print("\n--- CLINIC ANALYTICS ---")

    # Top 3 animal types treated
    animal_count = {}

    for t in treatments:
        animal = pets[t["pet_id"]]["animal"]
        animal_count[animal] = animal_count.get(animal, 0) + 1

    print("\nTop 3 Treated Animal Types:")

    top_animals = sorted(
        animal_count.items(),
        key=lambda x: x[1],
        reverse=True
    )

    for animal, count in top_animals[:3]:
        print(animal, ":", count)

    # Total revenue
    revenue = sum(t["charge"] for t in treatments)
    print("\nTotal Clinic Revenue: Rs.", revenue)

    # Most common treatment
    categories = {}

    for t in treatments:
        cat = t["category"]
        categories[cat] = categories.get(cat, 0) + 1

    if categories:
        common = max(categories, key=categories.get)
        print("Most Common Treatment:", common)
    else:
        print("No treatment records.")

    # Average treatment cost
    if treatments:
        average = revenue / len(treatments)
        print("Average Treatment Cost: Rs.", round(average, 2))
    else:
        print("No treatment costs available.")

    # Doctor-wise statistics
    print("\nDoctor-wise Appointment Statistics:")

    doctor_count = {}

    for a in appointments.values():
        doctor = a["doctor"]
        doctor_count[doctor] = doctor_count.get(doctor, 0) + 1

    for doctor, count in doctor_count.items():
        print(doctor, ":", count, "appointments")


# -------------------- D. SAVE AND LOAD DATA --------------------

def save_data():

    # Save pets in CSV
    with open("pets.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([
            "Pet ID", "Name", "Animal",
            "Breed", "Age", "Owner"
        ])

        for pid, p in pets.items():
            writer.writerow([
                pid, p["name"], p["animal"],
                p["breed"], p["age"], p["owner"]
            ])

    # Save appointments in JSON
    with open("appointments.json", "w") as f:
        json.dump(appointments, f, indent=4)

    # Save treatments and vaccinations in JSON
    with open("treatments.json", "w") as f:
        json.dump(treatments, f, indent=4)

    with open("vaccinations.json", "w") as f:
        json.dump(vaccinations, f, indent=4)

    print("All records saved successfully!")


def load_data():

    global pets, appointments, treatments, vaccinations

    try:
        with open("pets.csv", "r") as f:
            reader = csv.DictReader(f)

            pets = {}

            for row in reader:
                pets[row["Pet ID"]] = {
                    "name": row["Name"],
                    "animal": row["Animal"],
                    "breed": row["Breed"],
                    "age": row["Age"],
                    "owner": row["Owner"]
                }

        with open("appointments.json", "r") as f:
            appointments = json.load(f)

        with open("treatments.json", "r") as f:
            treatments = json.load(f)

        with open("vaccinations.json", "r") as f:
            vaccinations = json.load(f)

        print("Records loaded successfully!")

    except FileNotFoundError:
        print("Saved files not found. Starting with empty records.")


# -------------------- CLINIC REPORT --------------------

def clinic_report():

    print("\n========== PETCARE CLINIC REPORT ==========")

    print("\nTotal Registered Pets:", len(pets))
    print("Total Appointments:", len(appointments))
    print("Total Treatments:", len(treatments))
    print("Total Vaccinations:", len(vaccinations))

    print("\nTotal Revenue: Rs.",
          sum(t["charge"] for t in treatments))

    print("\nAppointment Details:")

    for aid, a in appointments.items():
        print(aid, a)

    print("\n===========================================")


# -------------------- MAIN MENU --------------------

def main():

    load_data()

    while True:

        print("\n========== PETCARE MANAGEMENT SYSTEM ==========")

        print("\n1. Register Pet")
        print("2. Display All Pets")
        print("3. Search Pet")
        print("4. Update Pet")
        print("5. Delete Pet")
        print("6. Owner-wise Pet Details")

        print("\n7. Schedule Appointment")
        print("8. Record Treatment")
        print("9. Update Appointment Status")
        print("10. View Medical History")

        print("\n11. Add Vaccination")
        print("12. View Due Vaccinations")

        print("\n13. Clinic Analytics")
        print("14. Generate Clinic Report")

        print("\n15. Save Data")
        print("16. Load Data")
        print("17. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            register_pet()

        elif choice == "2":
            display_pets()

        elif choice == "3":
            search_pet()

        elif choice == "4":
            update_pet()

        elif choice == "5":
            delete_pet()

        elif choice == "6":
            owner_details()

        elif choice == "7":
            schedule_appointment()

        elif choice == "8":
            record_treatment()

        elif choice == "9":
            update_appointment()

        elif choice == "10":
            medical_history()

        elif choice == "11":
            add_vaccination()

        elif choice == "12":
            due_vaccinations()

        elif choice == "13":
            clinic_analytics()

        elif choice == "14":
            clinic_report()

        elif choice == "15":
            save_data()

        elif choice == "16":
            load_data()

        elif choice == "17":
            save_data()
            print("Thank you for using PetCare!")
            break

        else:
            print("Invalid choice! Try again.")


# Run the program
main()
