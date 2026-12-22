from flask import * 

app = Flask("server")

@app.route("/main", methods = ["GET", "POST"])
def main_page():
    data = {"name": "anatoly", "age":23}
    data2 = ["apple", "banana","orange"]
    return render_template("index.html")


app.run()
