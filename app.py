from flask import Flask, render_template, jsonify, request
#view
#MVT

app = Flask(__name__)
students = [
    {"rol_num": '101',
     "name": "Rakesh",
     "email": "rahul123@gmail.com",
     "dep": "CSE"
     }
]
@app.route("/") #server
def home():
    return render_template("index.html")

@app.route("/students", methods = ["GET"])
def get_students():
    return jsonify(students)

@app.route("/students", methods = ["POST"])
def add_students():
    data = request.get_json()
    required = ["roll_no",'name', "email","deparment"]
    

if __name__ == "__main__":
    app.run(host="0.0.0.0",port=5000)