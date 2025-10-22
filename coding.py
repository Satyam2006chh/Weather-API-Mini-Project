import requests

def get_weather(city):
    api_key = "YOUR_API_KEY"  
    url = "https://api.openweathermap.org/data/2.5/weather"
    
    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"  # Celsius
    }
    
    try:
        response = requests.get(url, params=params)
        response.raise_for_status()  
        data = response.json()
        
        # Extract relevant info
        city_name = data["name"]
        temp = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        description = data["weather"][0]["description"]
        
        print(f"Weather in {city_name}:")
        print(f"Temperature: {temp}°C")
        print(f"Humidity: {humidity}%")
        print(f"Condition: {description}")
    
    except requests.exceptions.HTTPError as err:
        if response.status_code == 404:
            print("City not found. Please check the name!")
        else:
            print("HTTP error:", err)
    except requests.exceptions.RequestException as err:
        print("Request error:", err)

city = input("Enter city name: ")
get_weather(city)
