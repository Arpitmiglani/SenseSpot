from ml_model import recommender
from flask import request
from flask import Flask , jsonify
import pandas as pd 
from flask_cors import CORS

app = Flask(__name__)
CORS(app)
data = pd.read_csv('data/places.csv')


@app.route('/recommend' , methods= ['GET'])
def recommend_places ():
    mood = request.args.get('mood')

    if not mood :
        return jsonify ('error : mood parameter is required '),400
    
    recommendation = recommender(mood)
    return jsonify (recommendation)


@app.route('/')
def home ():
    return "Home page "

@app.route('/places')
def places ():
    places_lists = data.to_dict(orient='records')
    return jsonify(places_lists)

if __name__ == '__main__':
    app.run(debug=True)