from flask import Flask

app = Flask(__name__)

@app.route("/")

def home():
    return ("<h1>Olá, mundo! meu primeiro app em python</1>")
if __name__ == "__main__":
    app.run(debug= True)