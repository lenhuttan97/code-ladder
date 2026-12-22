students = {
    "SV01": ("Lan", 2005),
    "SV02": ("Minh", 2004),
    "SV03": ("Hoa", 2005),
}
checked_in = ["SV03", "SV01", "SV03"]

absent = set(students) - set(checked_in)
print("Số người có mặt:", len(set(checked_in)))
for student_id in absent:
    name, year = students[student_id]
    print(f"Vắng: {name} ({year})")
