import json
from flask import Flask
app = Flask(__name__)
@app.route('/getMyInfo')
def get_my_info():
    value = {
        'name': 'Juancito Pinto',
        'age': 12,
        'city': 'Potosi',
        'facebook': 'https://www.facebook.com/juancito.pinto',
    }
    return json.dumps(value)