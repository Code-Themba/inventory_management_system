from flask import Flask, json

app = Flask(__name__)

@app.get("/")
def home():return json.jsonify({
    "Greet":"Hello"
})

if __name__ == "__main__":
    app.run(debug=True, port=8000, load_dotenv=True)