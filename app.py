from flask import Flask, render_template_string, request, redirect

app = Flask(__name__)

students = []

@app.route('/')
def index():
    if not students:
        return render_template_string('''
            <!DOCTYPE html>
            <html>
            <head>
                <title>Student Grades</title>
            </head>
            <body>
                <h1>Student Grades</h1>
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
                    <p>No students registered.</p>
                    <p>0 registered students.</p>
                {% endif %}
            </body>
            </html>
        ''')

@app.route('/', methods=['POST'])
def add_student():
    name = request.form['name']
    grade = int(request.form['grade'])
    students.append({'name': name, 'grade': grade})
    return redirect('/')

def calculate_average_grade(students):
    if not students:
        return "No students registered."
    total_grade = sum(student['grade'] for student in students)
    average_grade = total_grade / len(students)
    return average_grade

def calculate_highest_grade(students):
    if not students:
        return "No students registered."
    highest_grade = max(student['grade'] for student in students)
    return highest_grade

def count_students(students):
    return len(students)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
