from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
        <head>
            <title>My DevOps Project</title>
        </head>
        <body>
            <h1>🚀 Welcome to My First DevOps Project</h1>
            <h2>Hello Gayu 👋</h2>
            <p>I am learning DevOps step by step and need to check if ci automation is working correctly or not.</p>
        </body>
    </html>
    """
@app.route("/about")
def about():
    return """
    <h1>About Me</h1>
    <p>My name is Gayathri.</p>
    <p>I am learning DevOps from scratch.</p>
    """

if __name__ == "__main__":
    app.run(debug=True)