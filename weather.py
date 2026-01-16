import requests

class Weather:
    def __init__(self, temperature, conditions, events):
        self.temperature = temperature
        self.conditions = conditions
        self.events = events
    
    def get_weather():
        url = 
        response = requests.get(url)
        data = response.json()
        current = data['days'][0]
        temperature = current.get('temp', 'N/A')
        conditions = current.get('conditions', 'N/A')
        events = current.get('events', [])
        return Weather(temperature, conditions, events)
    
if __name__ == "__main__":
    weather = Weather.get_weather()
    print(weather)