import csv
import sys
import os

def load_csv_data():
    filename = input("Enter the name of the CSV file to process (e.g., grades.csv): ")

    if not os.path.exists(filename):
        print(f"Error: The file '{filename}' was not found.")
        sys.exit(1)

    assignments = []

    try:
        with open(filename, mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file)

            for row in reader:
                assignments.append({
                    'assignment': row['assignment'],
                    'group': row['group'],
                    'score': float(row['score']),
                    'weight': float(row['weight'])
                })

        return assignments

    except Exception as e:
        print(f"An error occurred while reading the file: {e}")
        sys.exit(1)


def evaluate_grades(data):

    print("\n--- Processing Grades ---")

    if len(data) == 0:
        print("The CSV file is empty.")
        return

    total_weight = 0
    formative_weight = 0
    summative_weight = 0

    formative_grade = 0
    summative_grade = 0
    total_grade = 0

    failed_formative = []

    for item in data:

        score = item["score"]
        weight = item["weight"]
        group = item["group"]

        if score < 0 or score > 100:
            print("Error: Invalid score found.")
            return

        total_weight += weight

        if group.lower() == "formative":
            formative_weight += weight
            formative_grade += (score * weight) / 100

            if score < 50:
                failed_formative.append(item)

        elif group.lower() == "summative":
            summative_weight += weight
            summative_grade += (score * weight) / 100

        total_grade += (score * weight) / 100

    if total_weight != 100:
        print("Error: Total weight must equal 100.")
        return

    if formative_weight != 60:
        print("Error: Formative weight must equal 60.")
        return

    if summative_weight != 40:
        print("Error: Summative weight must equal 40.")
        return

    formative_percent = (formative_grade / formative_weight) * 100
    summative_percent = (summative_grade / summative_weight) * 100

    gpa = (total_grade / 100) * 5

    print(f"\nFinal Grade: {total_grade:.2f}%")
    print(f"GPA: {gpa:.2f}")

    if formative_percent >= 50 and summative_percent >= 50:
        print("STATUS: PASSED")
    else:
        print("STATUS: FAILED")

    if len(failed_formative) > 0:

        highest = failed_formative[0]["weight"]

        for assignment in failed_formative:
            if assignment["weight"] > highest:
                highest = assignment["weight"]

        print("\nEligible for Resubmission:")

        for assignment in failed_formative:
            if assignment["weight"] == highest:
                print("-", assignment["assignment"])


if __name__ == "__main__":
    course_data = load_csv_data()
    evaluate_grades(course_data)
