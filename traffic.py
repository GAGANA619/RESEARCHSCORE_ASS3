

junctions = [
    {
        "Junction ID": "J1",
        "Vehicle Count": 500,
        "Average Speed": 40,
        "Accident Count": 3,
        "Signal Delay": 10,
        "Pollution Index": 80,
        "Peak Hour Traffic": 450
    },
    {
        "Junction ID": "J2",
        "Vehicle Count": 700,
        "Average Speed": 35,
        "Accident Count": 6,
        "Signal Delay": 15,
        "Pollution Index": 95,
        "Peak Hour Traffic": 650
    },
    {
        "Junction ID": "J3",
        "Vehicle Count": 400,
        "Average Speed": 50,
        "Accident Count": 2,
        "Signal Delay": 8,
        "Pollution Index": 60,
        "Peak Hour Traffic": 380
    },
    {
        "Junction ID": "J4",
        "Vehicle Count": 800,
        "Average Speed": 30,
        "Accident Count": 8,
        "Signal Delay": 20,
        "Pollution Index": 110,
        "Peak Hour Traffic": 750
    },
    {
        "Junction ID": "J5",
        "Vehicle Count": 600,
        "Average Speed": 45,
        "Accident Count": 4,
        "Signal Delay": 12,
        "Pollution Index": 85,
        "Peak Hour Traffic": 550
    }
]


for j in junctions:
    j["Congestion"] = round(
        (j["Vehicle Count"] * j["Signal Delay"]) / j["Average Speed"], 2
    )


junctions.sort(key=lambda x: x["Congestion"], reverse=True)

print("Junction Rankings")
for i, j in enumerate(junctions, 1):
    print(i, j["Junction ID"], j["Congestion"])


print("\nAccident-Prone Junctions")
for j in junctions:
    if j["Accident Count"] >= 5:
        print(j["Junction ID"])


print("\nHeavily Polluted Junctions")
for j in junctions:
    if j["Pollution Index"] > 90:
        print(j["Junction ID"])


avg = sum(j["Congestion"] for j in junctions) / len(junctions)
print("\nAverage Congestion:", round(avg, 2))


busiest = max(junctions, key=lambda x: x["Peak Hour Traffic"])
print("\nBusiest Junction:", busiest["Junction ID"])


alerts = []
for j in junctions:
    if j["Congestion"] > 200:
        alerts.append(f"Alert: Heavy Traffic at {j['Junction ID']}")

print("\nTraffic Alerts")
for alert in alerts:
    print(alert)


with open("traffic_alerts.txt", "w") as file:
    for alert in alerts:
        file.write(alert + "\n")

print("\nAlerts saved successfully.")


print("\nReading Alerts")
with open("traffic_alerts.txt", "r") as file:
    print(file.read())


print("Top 5 Congestion Points")
for j in junctions[:5]:
    print(j["Junction ID"], j["Congestion"])