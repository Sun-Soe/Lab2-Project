def compute_grades(self):

    # Get number of students from QLineEdit
    try:
        student_count = int(self.ui.studentInput.text())
    except ValueError:
        self.ui.resultDisplay.setText('<span style="color:red">Enter a valid number of students</span>')
        return

    # Get scores from QLineEdit, split by spaces
    scores_text = self.ui.scoresInput.text()
    scores_list = scores_text.split()

    # Validate number of scores
    if len(scores_list) < student_count:
        self.ui.resultDisplay.setText(
            f'<span style="color:red">Enter exactly {student_count} scores</span>')
        return

    # Convert string scores to integers
    try:
        scores = [int(num) for num in scores_list[:student_count]]
    except ValueError:
        self.ui.resultDisplay.setText('<span style="color:red">Scores must be numbers</span>')
        return

    # Find best score
    best = max(scores)

    # Compute grades and prepare result text
    result_text = ""
    for i, score in enumerate(scores):
        if score >= best - 10:
            grade = 'A'
        elif score >= best - 20:
            grade = 'B'
        elif score >= best - 30:
            grade = 'C'
        elif score >= best - 40:
            grade = 'D'
        else:
            grade = 'F'
        result_text += f"Student {i + 1} score is {score} and grade is {grade}\n"

    # Display results in GUI QLabel or QTextEdit
    self.ui.resultDisplay.setText(result_text)

