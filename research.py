

faculty_list = [
    {
        "Faculty ID": 101,
        "Faculty Name": "Alice",
        "Department": "CSE",
        "Publications": 40,
        "H-index": 20,
        "Budget": 150000,
        "Collaboration": 90
    },
    {
        "Faculty ID": 102,
        "Faculty Name": "Bob",
        "Department": "ECE",
        "Publications": 35,
        "H-index": 18,
        "Budget": 90000,
        "Collaboration": 80
    },
    {
        "Faculty ID": 103,
        "Faculty Name": "Charlie",
        "Department": "CSE",
        "Publications": 50,
        "H-index": 25,
        "Budget": 200000,
        "Collaboration": 95
    },
    {
        "Faculty ID": 104,
        "Faculty Name": "David",
        "Department": "MECH",
        "Publications": 30,
        "H-index": 15,
        "Budget": -5000,
        "Collaboration": 70
    }
]


for f in faculty_list:
    score = (0.4 * f["Publications"]) + (0.3 * f["H-index"]) + (0.3 * f["Collaboration"])
    f["Research Score"] = round(score, 2)


for f in faculty_list:
    if f["Research Score"] >= 70:
        f["Grant"] = 150000
    elif f["Research Score"] >= 50:
        f["Grant"] = 100000
    else:
        f["Grant"] = 50000


print("\nFaculty receiving grants above 100000")
for f in faculty_list:
    if f["Grant"] > 100000:
        print(f["Faculty Name"], f["Grant"])


dept = {}
for f in faculty_list:
    if f["Budget"] >= 0:
        dept[f["Department"]] = dept.get(f["Department"], 0) + f["Budget"]

print("\nDepartment receiving maximum funding:")
print(max(dept, key=dept.get), dept[max(dept, key=dept.get)])


faculty_list.sort(key=lambda x: x["Research Score"], reverse=True)

print("\nFaculty Rankings")
for i, f in enumerate(faculty_list, 1):
    print(i, f["Faculty Name"], f["Research Score"])


avg = sum(f["Research Score"] for f in faculty_list) / len(faculty_list)
print("\nAverage Research Score:", round(avg, 2))


print("\nTop Performer:", faculty_list[0]["Faculty Name"])


with open("rankings.txt", "w") as file:
    for i, f in enumerate(faculty_list, 1):
        file.write(f"{i}. {f['Faculty Name']} - {f['Research Score']}\n")

print("\nRankings saved successfully.")


print("\nReading Rankings")
with open("rankings.txt", "r") as file:
    print(file.read())


print("Checking Invalid Budgets")
for f in faculty_list:
    try:
        if f["Budget"] < 0:
            raise ValueError("Invalid Budget")
        print(f["Faculty Name"], "Budget is valid")
    except ValueError:
        print(f["Faculty Name"], "Invalid Budget")