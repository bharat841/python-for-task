from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello():
    return "✅ Hello Sameer! Your Flask app is working on the browser."

@app.route('/about')
def about():
    return "👨‍💻 This is a simple Python Flask web app running in Docker."

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
