from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
        <head>
            <title>Hello World</title>
            <style>
                body {
                    background-color: #f4f4f9;
                    font-family: Arial, sans-serif;
                    text-align: center;
                    padding-top: 100px;
                }
                h1 {
                    color: #4CAF50;
                    font-size: 3rem;
                }
                p {
                    color: #555;
                    font-size: 1.2rem;
                }
            </style>
        </head>
        <body>
            <h1>Hello, World! 🌍</h1>
            <p>Welcome to your first Flask app with inline styles!</p>
        </body>
    </html>
    """
