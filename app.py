from flask import Flask, render_template_string, request, redirect

app = Flask(__name__)

students = []

def render_main_page(students, error_message=None):
    return render_template_string('''
        <!DOCTYPE html>
        <html>
        <head>
            <title>Student Grades</title>
        </head>
        <body>
            <h1>Student Grades</h1>
            {% if error_message %}
                <p style="color: red;">{{ error_message }}</p>
            {% endif %}
            <form method="post">
                <label for="name">Name:</label>
                <input type="text" id="name" name="name"><br><br>
                <label for="grade">Grade:</label>
                <input type="number" id="grade" name="grade"><br><br>
                <input type="submit" value="Add Student">
            </form>
            <table border="1">
                <tr>
                    <th>Name</th>
                    <th>Grade</th>
                </tr>
                {% for student in students %}
                <tr>
                    <td>{{ student['name'] }}</td>
                    <td>{{ student['grade'] }}</td>
                </tr>
                {% endfor %}
            </table>
            {% if students %}
                <p>Average Grade: {{ calculate_average_grade(students) }}</p>
                <p>Highest Grade: {{ calculate_highest_grade(students) }}</p>
                <p>Registered Students: {{ count_students(students) }}</p>
            {% else %}
                <p>No students registered</p>
                <p>0 registered students</p>
            {% endif %}
        </body>
        </html>
    ''', students=students, calculate_average_grade=calculate_average_grade, calculate_highest_grade=calculate_highest_grade, count_students=count_students, error_message=error_message)

@app.route('/')
def index():
    return render_main_page(students)

@app.route('/', methods=['POST'])
def add_student():
    try:
        name = request.form['name'].strip()
        grade = int(request.form['grade'])
        if not name:
            return render_main_page(students, "Name cannot be empty"), 400
        if grade < 0 or grade > 100:
            return render_main_page(students, "Grade must be between 0 and 100"), 400
        students.append({'name': name, 'grade': grade})
        return redirect('/')
    except ValueError:
        return render_main_page(students, "Grade must be an integer"), 400

def calculate_average_grade(students):
    if not students:
        return "0"
    total_grade = sum(student['grade'] for student in students)
    average_grade = total_grade / len(students)
    return average_grade

def calculate_highest_grade(students):
    if not students:
        return None
    highest_grade = max(students, key=lambda student: student['grade'])
    return highest_grade['name'], highest_grade['grade']

def count_students(students):
    return len(students)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
