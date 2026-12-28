
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello Nishchal! Azure CI/CD Pipeline is working!"

@app.route("/health")
def health():
    return {"status": "healthy"}

if __name__ == "__main__":
    print("Starting Azure CI/CD application...")
    app.run(host="0.0.0.0", port=8000, debug=True)

