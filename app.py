from flask import Flask

app = Flask(__name__)
app.config['SECRET_KEY'] = 'dev-secret-for-now'  # temporary, later .env me rakhain gay

@app.route('/')
def home():
    return "Hello Rumaisa! Flask chal raha hai. 🔥"

if __name__ == "__main__":
    app.run(debug=True)
