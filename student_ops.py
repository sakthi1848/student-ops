"""Student Operations Utility in Python."""


def read_marks(prompt):
    """Read marks between 0 and 100."""
    while True:
        try:
            marks = float(input(prompt).strip())
        except ValueError:
            print("Please enter a valid numeric mark.")
            continue
        if 0 <= marks <= 100:
            return marks
        print("Marks must be between 0 and 100.")


def compute_grade(marks):
    """Return letter grade from numeric marks."""
    if marks >= 90:
        return "A+"
    if marks >= 75:
        return "A"
    if marks >= 60:
        return "B"
    if marks >= 50:
        return "C"
    return "F"


def main():
    records = []

    while True:
        print("\n=== Student Operations ===")
        print("1. Add Record  2. Display All  3. Class Statistics  4. Exit")
        choice = input("Enter choice: ").strip()

        if choice == "1":
            name = input("Student Name: ").strip()
            if not name:
                print("Name cannot be empty.")
                continue
            marks = read_marks("Marks (0-100): ")
            records.append({"name": name, "marks": marks, "grade": compute_grade(marks)})
            print("Record added.")

        elif choice == "2":
            if not records:
                print("No records available.")
            else:
                for idx, rec in enumerate(records, start=1):
                    print(f"{idx}. {rec['name']} | Marks: {rec['marks']} | Grade: {rec['grade']}")

        elif choice == "3":
            if not records:
                print("No records to analyze.")
                continue
            avg = sum(r["marks"] for r in records) / len(records)
            top = max(records, key=lambda r: r["marks"])
            passed = sum(1 for r in records if r["marks"] >= 50)
            print(f"Total: {len(records)} | Passed: {passed} | Average: {avg:.2f} | Topper: {top['name']} ({top['marks']})")

        elif choice == "4":
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
