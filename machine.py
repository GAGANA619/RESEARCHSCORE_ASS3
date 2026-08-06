

machines = [
    {
        "Machine ID": 1,
        "Plant": "Plant A",
        "Operating Hours": 120,
        "Downtime": 10,
        "Energy": 500,
        "Units": 1000,
        "Maintenance": 3000
    },
    {
        "Machine ID": 2,
        "Plant": "Plant A",
        "Operating Hours": 150,
        "Downtime": 20,
        "Energy": 700,
        "Units": 1100,
        "Maintenance": 5000
    },
    {
        "Machine ID": 3,
        "Plant": "Plant B",
        "Operating Hours": 100,
        "Downtime": 5,
        "Energy": 400,
        "Units": 900,
        "Maintenance": 2500
    }
]


for m in machines:
    m["Efficiency"] = round(
        m["Units"] / (m["Operating Hours"] - m["Downtime"]), 2
    )


for m in machines:
    m["Cost Per Unit"] = round(
        m["Maintenance"] / m["Units"], 2
    )


print("Inefficient Machines")
for m in machines:
    if m["Efficiency"] < 8:
        print(m["Machine ID"])


highest = max(machines, key=lambda x: x["Maintenance"])
print("\nHighest Maintenance Cost:")
print(highest["Machine ID"], highest["Maintenance"])


plant_eff = {}
plant_count = {}

for m in machines:
    plant = m["Plant"]
    plant_eff[plant] = plant_eff.get(plant, 0) + m["Efficiency"]
    plant_count[plant] = plant_count.get(plant, 0) + 1

print("\nPlant-wise Efficiency")
for plant in plant_eff:
    print(plant, round(plant_eff[plant] / plant_count[plant], 2))


print("\nMachines requiring preventive maintenance")
for m in machines:
    if m["Maintenance"] > 4000:
        print(m["Machine ID"])


machines.sort(key=lambda x: x["Efficiency"], reverse=True)

print("\nMachines Sorted by Efficiency")
for m in machines:
    print(m["Machine ID"], m["Efficiency"])


with open("maintenance_report.txt", "w") as file:
    for m in machines:
        file.write(
            f"{m['Machine ID']} {m['Efficiency']} {m['Cost Per Unit']}\n"
        )

print("\nMaintenance Report Saved")

print("\nReading Report")
with open("maintenance_report.txt", "r") as file:
    print(file.read())