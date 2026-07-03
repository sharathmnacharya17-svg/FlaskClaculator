from flask import Flask, render_template, request

# Create the Flask application
app = Flask(__name__)

# Home page
@app.route("/", methods=["GET", "POST"])
def calculator():

    result = None

    if request.method == "POST":

        # Get data from the HTML form
        num1 = float(request.form["num1"])
        num2 = float(request.form["num2"])
        operation = request.form["operation"]

        # Perform the calculation
        if operation == "+":
            result = num1 + num2

        elif operation == "-":
            result = num1 - num2

        elif operation == "*":
            result = num1 * num2

        elif operation == "/":
            if num2 != 0:
                result = num1 / num2
            else:
                result = "Cannot divide by zero"

    return render_template("index.html", result=result)


# Run the application
if __name__ == "__main__":
    app.run(debug=True)