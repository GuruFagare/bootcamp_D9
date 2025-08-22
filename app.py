from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Day 9 Practical</title>
        <style>
            body {
                background-color: white;
                text-align: center;
                margin-top: 20%;
                font-family: Arial, sans-serif;
            }
            h1 {
                font-size: 48px;
                font-weight: bold;
                color: black;
            }
        </style>
    </head>
    <body>
        <h1>Hello its day9 practical</h1>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
