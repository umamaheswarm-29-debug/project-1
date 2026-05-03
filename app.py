from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Grade points mapping
GRADE_POINTS = {"O": 10, "A+": 9, "A": 8, "B+": 7, "C": 5, "P": 4, "F": 0}

@app.route("/", methods=["GET", "POST"])
def index():
    # Handle Reset: Redirect to clear all state
    if request.method == "POST" and "reset" in request.form:
        return redirect(url_for("index"))

    cgpa = None
    subject_count = 0
    input_data = [] 

    if request.method == "POST":
        # Get the number of subjects from the form
        subject_count_raw = request.form.get("subject_count", 0)
        subject_count = int(subject_count_raw) if subject_count_raw else 0
        
        # Retrieve lists from the form to keep inputs filled
        course_names = request.form.getlist("course_name[]")
        credits_list = request.form.getlist("credits[]")
        grades_list = request.form.getlist("grade[]")
        
        # Populate input_data list for the template to re-render fields
        for i in range(subject_count):
            input_data.append({
                "course": course_names[i] if i < len(course_names) else "",
                "credit": credits_list[i] if i < len(credits_list) else "",
                "grade": grades_list[i] if i < len(grades_list) else "O"
            })

        # If "Calculate" was pressed, perform calculation
        if "calculate" in request.form:
            total_credits = 0
            total_points = 0
            
            for i in range(subject_count):
                try:
                    cred = int(credits_list[i])
                    grad = grades_list[i].strip().upper()
                    point = GRADE_POINTS.get(grad, 0)
                    total_credits += cred
                    total_points += (cred * point)
                except (ValueError, IndexError):
                    continue
            
            if total_credits > 0:
                cgpa = round(total_points / total_credits, 2)

    return render_template("index.html", cgpa=cgpa, input_data=input_data, subject_count=subject_count)

if __name__ == "__main__":
    app.run(debug=True, port=8000)