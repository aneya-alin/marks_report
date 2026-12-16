# marks_report

`marks.csv` contains student IDs, names, and subject marks. Run
`python marks_report.py` to calculate and print each student's average.
To search for specific students, pass comma-separated IDs:
`python marks_report.py --student-ids S001,S002`.

The GitHub Actions workflow runs on pushes and can also be started manually.
Enter student IDs in the `student_ids` input to print only those students;
leave it blank to print averages for everyone.