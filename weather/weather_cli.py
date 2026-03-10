import requests

# === CHANGE THIS LINE WITH YOUR KEY ===
api_key = "83185c4200615dfab0301eabd0f9d5d1"

print("🌤️ Weather Tool Ready!")
print("Type 'q' to quit anytime")

while True:
    city = input("\nEnter city name (example: London): ").strip()
    if city.lower() in ['q', 'quit', 'exit']:
        print("Goodbye! 👋")
        break
    if not city:
        continue

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    
    try:
        response = requests.get(url)
        data = response.json()
        
        if data.get("cod") != 200:
            print("❌ Error:", data.get("message", "Something wrong"))
            continue
            
        main = data["main"]
        weather = data["weather"][0]
        
        print(f"\n✅ Weather in {data['name']}:")
        print(f"Description: {weather['description'].capitalize()}")
        print(f"Temperature: {main['temp']:.1f} °C")
        print(f"Feels like: {main['feels_like']:.1f} °C")
        print(f"Humidity: {main['humidity']}%")
        print(f"Wind speed: {data['wind']['speed']} m/s")
        
    except:
        print("❌ Cannot connect. Check internet or API key.")