import argparse
import csv
from pathlib import Path


def read_marks(csv_path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with csv_path.open(newline="", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)
        if reader.fieldnames is None:
            raise ValueError("The CSV file is empty or missing a header row.")

        subject_columns = [
            column
            for column in reader.fieldnames
            if column not in {"Student_ID", "Name"}
        ]
        if "Student_ID" not in reader.fieldnames or "Name" not in reader.fieldnames:
            raise ValueError("CSV headers must include Student_ID and Name.")
        if not subject_columns:
            raise ValueError("CSV must include at least one subject column.")

        rows = list(reader)
        for row_number, row in enumerate(rows, start=2):
            for column in subject_columns:
                try:
                    mark = float(row[column])
                except (TypeError, ValueError) as error:
                    raise ValueError(
                        f"Invalid mark in row {row_number}, column {column}."
                    ) from error
                if not 0 <= mark <= 100:
                    raise ValueError(
                        f"Mark in row {row_number}, column {column} "
                        "must be between 0 and 100."
                    )

        return subject_columns, rows


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Calculate and print average marks for students in marks.csv."
    )
    parser.add_argument(
        "--student-ids",
        default="",
        help="Optional comma-separated student IDs to search for.",
    )
    args = parser.parse_args()

    subject_columns, rows = read_marks(Path(__file__).with_name("marks.csv"))
    requested_ids = list(
        dict.fromkeys(
            student_id.strip()
            for student_id in args.student_ids.split(",")
            if student_id.strip()
        )
    )

    if requested_ids:
        students_by_id = {row["Student_ID"]: row for row in rows}
        missing_ids = [
            student_id
            for student_id in requested_ids
            if student_id not in students_by_id
        ]
        if missing_ids:
            raise ValueError(f"Unknown student ID(s): {', '.join(missing_ids)}")
        selected_rows = [students_by_id[student_id] for student_id in requested_ids]
    else:
        selected_rows = rows

    print("Student_ID | Name | Average_Marks")
    for row in selected_rows:
        marks = [float(row[column]) for column in subject_columns]
        average = sum(marks) / len(marks)
        print(f"{row['Student_ID']} | {row['Name']} | {average:.2f}")


if __name__ == "__main__":
    main()
