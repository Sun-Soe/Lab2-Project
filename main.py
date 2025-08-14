import sys
import csv
from PyQt6.QtWidgets import QApplication, QMainWindow
from lab2_grader_ui import Ui_MainWindow  # My .ui file converted to Python


class GradeCalculator(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        # List of score input QLineEdits
        self.score_inputs = [
            self.ui.score1Input,
            self.ui.score2Input,
            self.ui.score3Input,
            self.ui.score4Input
        ]

        # Connect buttons
        self.ui.computeButton.clicked.connect(self.compute_grades)
        self.ui.clearButton.clicked.connect(self.clear_inputs)

        # Update score fields dynamically when attempts input changes
        self.ui.attemptsInput.textChanged.connect(self.update_score_fields)

    def update_score_fields(self):
        """Enable only the number of score fields based on attempts"""
        try:
            attempts = int(self.ui.attemptsInput.text())
            if attempts < 1 or attempts > 4:
                self.ui.resultLabel.setText(
                    '<span style="color:red">Attempts must be between 1 and 4</span>')
                attempts = 0
            else:
                self.ui.resultLabel.clear()

            for i, score_input in enumerate(self.score_inputs):
                score_input.setEnabled(i < attempts)
                if i >= attempts:
                    score_input.clear()
        except ValueError:
            for score_input in self.score_inputs:
                score_input.setEnabled(False)

    def compute_grades(self):
        """Compute grades and save to CSV"""
        first = self.ui.firstNameInput.text().strip()
        last = self.ui.lastNameInput.text().strip()

        # Validate names
        if not first or not last:
            self.ui.resultLabel.setText(
                '<span style="color:red">First and Last names cannot be empty</span>')
            return

        # Validate attempts
        try:
            attempts = int(self.ui.attemptsInput.text())
            if attempts < 1 or attempts > 4:
                self.ui.resultLabel.setText(
                    '<span style="color:red">Attempts must be between 1 and 4</span>')
                return
        except ValueError:
            self.ui.resultLabel.setText(
                '<span style="color:red">Attempts must be a number</span>')
            return

        # Validate scores
        scores = []
        for i in range(attempts):
            try:
                score = float(self.score_inputs[i].text())
                if score < 0 or score > 100:
                    raise ValueError
                scores.append(score)
            except ValueError:
                self.ui.resultLabel.setText(
                    f'<span style="color:red">Score {i+1} must be between 0 and 100</span>')
                return

        # Compute letter grades
        grades = []
        for score in scores:
            if score >= 90:
                grades.append('A')
            elif score >= 80:
                grades.append('B')
            elif score >= 70:
                grades.append('C')
            elif score >= 60:
                grades.append('D')
            else:
                grades.append('F')

        # Show success message
        self.ui.resultLabel.setText(
            '<span style="color:green">Grades computed successfully!</span>')

        # Save results to CSV
        self.save_to_csv(first, last, scores, grades)

    def save_to_csv(self, first, last, scores, grades):
        """Save student info, scores, grades, and a summary row to CSV"""
        try:
            filename = "grades.csv"
            with open(filename, "a", newline="") as file:
                writer = csv.writer(file)
                writer.writerow([first, last] + scores + grades)

                # Summary row: highest, lowest, average
                high = max(scores)
                low = min(scores)
                avg = sum(scores) / len(scores)
                writer.writerow(["Summary", "", "Highest", high, "Lowest", low, "Average", f"{avg:.2f}"])
        except Exception as e:
            self.ui.resultLabel.setText(
                f'<span style="color:red">Error saving CSV: {e}</span>')

    def clear_inputs(self):
        """Clear all input fields and result label"""
        self.ui.firstNameInput.clear()
        self.ui.lastNameInput.clear()
        self.ui.attemptsInput.clear()
        for score_input in self.score_inputs:
            score_input.clear()
        self.ui.resultLabel.setText("")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = GradeCalculator()
    window.show()
    sys.exit(app.exec())
