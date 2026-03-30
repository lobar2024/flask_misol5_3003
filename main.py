from flask import Flask, render_template

app = Flask(__name__)

@app.route('/city')
def city_page():
    return render_template('city.html')

if __name__ == '__main__':
    app.run(debug=True)
