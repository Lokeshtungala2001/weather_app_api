# # without template
# from flask import Flask, jsonify, request
# import requests
#
# app = Flask(__name__)
#
# API_KEY = "0ad36489d185f23252ebf37758e67a2a"  # Your OpenWeatherMap API key
#
# @app.route("/", methods=["GET"])
# def home():
#     return jsonify({"message": "Welcome! Use /weather?city=CityName to get weather."})
#
# @app.route("/weather", methods=["GET"])
# def get_weather():
#     city = request.args.get("city")
#     if not city:
#         return jsonify({"error": "Please provide a city name using ?city=CityName"}), 400
#
#     # Replace spaces with + for multi-word cities
#     city_query = city.replace(" ", "+")
#     url = f"http://api.openweathermap.org/data/2.5/weather?q={city_query}&appid={API_KEY}&units=metric"
#
#     try:
#         response = requests.get(url)
#         data = response.json()
#
#         if response.status_code != 200:
#             return jsonify({"error": data.get("message", "City not found!")}), response.status_code
#
#         weather_data = {
#             "city": data["name"],
#             "temperature": data["main"]["temp"],
#             "description": data["weather"][0]["description"],
#             "icon": f"http://openweathermap.org/img/wn/{data['weather'][0]['icon']}@2x.png"
#         }
#         return jsonify(weather_data)
#
#     except Exception as e:
#         return jsonify({"error": str(e)}), 500
#
# if __name__ == "__main__":
#     app.run(debug=True, use_reloader=False)


#with template
from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)
API_KEY = "0ad36489d185f23252ebf37758e67a2a"

# HTML form route
@app.route("/", methods=["GET", "POST"])
def home():
    weather_data = None
    if request.method == "POST":
        city = request.form.get("city")
        weather_data = get_weather_data(city)
    return render_template("index.html", weather=weather_data)

# JSON API route
@app.route("/weather")
def weather_api():
    city = request.args.get("city")
    if not city:
        return jsonify({"error":"Please provide a city name using ?city=CityName"}), 400
    return jsonify(get_weather_data(city))

# Function to fetch weather
def get_weather_data(city):
    city_query = city.replace(" ", "+")
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city_query}&appid={API_KEY}&units=metric"
    response = requests.get(url)
    data = response.json()
    if response.status_code != 200:
        return {"error": data.get("message","City not found!")}
    return {
        "city": data["name"],
        "temperature": data["main"]["temp"],
        "description": data["weather"][0]["description"],
        "icon": f"http://openweathermap.org/img/wn/{data['weather'][0]['icon']}@2x.png"
    }

if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)

