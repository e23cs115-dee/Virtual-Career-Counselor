from flask import Flask, render_template, request, redirect, url_for, session, flash
import json
import os

app = Flask(__name__)
app.secret_key = 'neural-career-matrix-2026-super-secure'

DATA_FILE = "registrations.json"

# ---------------- HELPERS ----------------
def is_logged_in():
    return 'username' in session

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return []

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

# ---------------- LOGIN ----------------
@app.route('/', methods=['GET', 'POST'])
@app.route('/login', methods=['GET', 'POST'])
def login():
    if is_logged_in():
        return redirect(url_for('dashboard'))

    if request.method == 'POST':
        username = request.form.get('username').lower().strip()
        password = request.form.get('password').strip()

        if username == 'virtual career' and password == 'counselor':
            session['username'] = username
            flash('🚀 Welcome!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('❌ Invalid Login', 'error')

    return render_template('index.html')   # ✅ your index.html

# ---------------- DASHBOARD ----------------
@app.route('/dashboard')
def dashboard():
    if not is_logged_in():
        return redirect(url_for('login'))
    return render_template('dashboard.html', username=session['username'])

# ---------------- AWS REGISTER ----------------
@app.route('/aws_register', methods=['GET', 'POST'])
def aws_register():
    if not is_logged_in():
        return redirect(url_for('login'))

    if request.method == 'POST':
        first_name = request.form.get('first_name')
        last_name = request.form.get('last_name')
        email = request.form.get('email')
        phone = request.form.get('phone')
        courses = request.form.getlist('courses')

        data = load_data()

        student = {
            "name": f"{first_name} {last_name}",
            "email": email,
            "phone": phone,
            "courses": ", ".join(courses)
        }

        data.append(student)
        save_data(data)

        flash('✅ Registration Successful!', 'success')

        # 👉 first selected course pass pannum
        course = courses[0] if courses else "AWS Cloud Practitioner"

        return redirect(url_for('career_path',
                                first_name=first_name,
                                selected_course=course))

    return render_template('AWS_rgister.html')  # ⚠️ spelling match panniruken

# ---------------- REGISTER LIST ----------------
@app.route('/aws_list')
def aws_list():
    if not is_logged_in():
        return redirect(url_for('login'))

    return render_template('Register.html', registrations=load_data())

# ---------------- CAREER PATH ----------------
@app.route('/career_path')
def career_path():
    if not is_logged_in():
        return redirect(url_for('login'))

    first_name = request.args.get('first_name', 'User')
    selected_course = request.args.get('selected_course', 'AWS Cloud Practitioner')

    return render_template('career path.html',
                           first_name=first_name,
                           selected_course=selected_course)

# ---------------- COURSE RECOMMEND ----------------
@app.route('/course_recommendations', methods=['GET', 'POST'])
def recommendations():
    if not is_logged_in():
        return redirect(url_for('login'))

    if request.method == 'POST':
        selected = request.form.getlist('courses')

        if not selected:
            flash("Please select at least one course!", "danger")
        else:
            flash(f"Successfully Enrolled in {len(selected)} Courses! 🚀", "success")

        return redirect(url_for('recommendations'))

    return render_template('coursee_recommended.html')

# ---------------- JOB ----------------
@app.route('/job_recommendations')
def job_recommendations():
    if not is_logged_in():
        return redirect(url_for('login'))

    return render_template('job_recommended.html')

# ---------------- COUNSEL ----------------
@app.route('/counsel')
def counsel():
    if not is_logged_in():
        return redirect(url_for('login'))

    return "<h2>Career Counseling Page (Add UI)</h2>"

# ---------------- ABOUT ----------------
@app.route('/about')
def about():
    return render_template('about.html')

# ---------------- AWS HUB ----------------
@app.route('/aws_learning_dashboard')
def aws_learning_dashboard():
    if not is_logged_in():
        return redirect(url_for('login'))

    return "<h2>AWS Learning Hub (Add page later)</h2>"

# ---------------- LOGOUT ----------------
@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

# ---------------- RUN ----------------
if __name__ == '__main__':
    app.run(debug=True)