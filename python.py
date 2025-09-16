from flask import Flask, render_template
import mysql.connector

mydb = mysql.connector.connect(
  host="localhost",
  user="root",
  password="Gabriel6@"
)

app = Flask(__name__)
@app.route("/")
def home():
    return render_template("index.html", msg = mydb)

@app.route("/index")
def index():
    return render_template("index.html", msg = mydb)

@app.route("/page2")
def page2():
    return render_template("page2.html", msg = mydb)

@app.route("/content")
def content():
    return render_template("content.html", msg=mydb)

@app.route("/sidebar")
def sidebar():
    return render_template("sidebar.html", msg=mydb)



if __name__ == '__main__':
    app.run(debug=True)