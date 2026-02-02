from ml_model import recommender
import json

user_mood = 'quick bite '
recommended = recommender(user_mood)
print(json.dumps(recommended , indent= 2))