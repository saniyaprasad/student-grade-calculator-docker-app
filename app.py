from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h2>Student Grade Calculator</h2>
    <form action="/result" method="post">
        Student Name:<br>
        <input type="text" name="name"><br><br>

        Math Marks:<br>
        <input type="number" name="math"><br><br>

        Science Marks:<br>
        <input type="number" name="science"><br><br>

        English Marks:<br>
        <input type="number" name="english"><br><br>

        <input type="submit" value="Calculate Grade">
    </form>
    """

@app.route("/result", methods=["POST"])
def result():
    name = request.form["name"]
    math = int(request.form["math"])
    science = int(request.form["science"])
    english = int(request.form["english"])

    average = (math + science + english) / 3

    if average >= 90:
        grade = "A"
    elif average >= 75:
        grade = "B"
    elif average >= 60:
        grade = "C"
    elif average >= 40:
        grade = "D"
    else:
        grade = "Fail"

    return f"""
    <h2>Result</h2>
    <p><b>Name:</b> {name}</p>
    <p><b>Math:</b> {math}</p>
    <p><b>Science:</b> {science}</p>
    <p><b>English:</b> {english}</p>
    <p><b>Average:</b> {average:.2f}</p>
    <p><b>Grade:</b> {grade}</p>
    <br>
    <a href="/">Go Back</a>
    """

if __name__ == "__main__":
    app.run(debug=True,port=5001)
