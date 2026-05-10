"""
Simulation Data — ClimateGuard AI
Realistic city weather profiles for offline/demo mode.
No API key required when using this data.
"""

SIMULATED_CITIES = {
    "mumbai": {
        "temp": 34.0, "feels_like": 38.5, "humidity": 88,
        "wind_speed": 18.0, "precipitation_prob": 75,
        "visibility": 4.0, "pressure": 1008, "aqi": 142,
        "uv_index": 9, "description": "Heavy Rain Expected",
        "icon": "10d", "country": "IN", "lat": 19.07, "lon": 72.87,
    },
    "delhi": {
        "temp": 42.0, "feels_like": 46.0, "humidity": 35,
        "wind_speed": 12.0, "precipitation_prob": 5,
        "visibility": 3.0, "pressure": 998, "aqi": 285,
        "uv_index": 11, "description": "Hazy Sunshine",
        "icon": "50d", "country": "IN", "lat": 28.61, "lon": 77.20,
    },
    "kolkata": {
        "temp": 36.0, "feels_like": 41.0, "humidity": 82,
        "wind_speed": 22.0, "precipitation_prob": 60,
        "visibility": 6.0, "pressure": 1004, "aqi": 160,
        "uv_index": 8, "description": "Thunderstorm Possible",
        "icon": "11d", "country": "IN", "lat": 22.57, "lon": 88.36,
    },
    "bangalore": {
        "temp": 26.0, "feels_like": 27.5, "humidity": 68,
        "wind_speed": 14.0, "precipitation_prob": 30,
        "visibility": 10.0, "pressure": 1012, "aqi": 75,
        "uv_index": 6, "description": "Partly Cloudy",
        "icon": "02d", "country": "IN", "lat": 12.97, "lon": 77.59,
    },
    "chennai": {
        "temp": 37.0, "feels_like": 43.0, "humidity": 78,
        "wind_speed": 20.0, "precipitation_prob": 50,
        "visibility": 7.0, "pressure": 1006, "aqi": 110,
        "uv_index": 10, "description": "Hot & Humid",
        "icon": "04d", "country": "IN", "lat": 13.08, "lon": 80.27,
    },
    "hyderabad": {
        "temp": 38.0, "feels_like": 42.0, "humidity": 55,
        "wind_speed": 16.0, "precipitation_prob": 20,
        "visibility": 9.0, "pressure": 1005, "aqi": 95,
        "uv_index": 9, "description": "Sunny",
        "icon": "01d", "country": "IN", "lat": 17.39, "lon": 78.49,
    },
    "pune": {
        "temp": 30.0, "feels_like": 32.0, "humidity": 60,
        "wind_speed": 10.0, "precipitation_prob": 25,
        "visibility": 10.0, "pressure": 1010, "aqi": 70,
        "uv_index": 7, "description": "Mostly Sunny",
        "icon": "01d", "country": "IN", "lat": 18.52, "lon": 73.86,
    },
    "london": {
        "temp": 14.0, "feels_like": 12.0, "humidity": 78,
        "wind_speed": 30.0, "precipitation_prob": 55,
        "visibility": 7.0, "pressure": 1010, "aqi": 60,
        "uv_index": 2, "description": "Overcast",
        "icon": "04d", "country": "GB", "lat": 51.51, "lon": -0.13,
    },
    "new york": {
        "temp": 22.0, "feels_like": 23.0, "humidity": 60,
        "wind_speed": 20.0, "precipitation_prob": 15,
        "visibility": 10.0, "pressure": 1015, "aqi": 85,
        "uv_index": 6, "description": "Partly Cloudy",
        "icon": "02d", "country": "US", "lat": 40.71, "lon": -74.01,
    },
    "tokyo": {
        "temp": 28.0, "feels_like": 31.0, "humidity": 72,
        "wind_speed": 14.0, "precipitation_prob": 35,
        "visibility": 8.0, "pressure": 1009, "aqi": 55,
        "uv_index": 7, "description": "Warm & Humid",
        "icon": "02d", "country": "JP", "lat": 35.68, "lon": 139.69,
    },
    "dubai": {
        "temp": 44.0, "feels_like": 48.0, "humidity": 40,
        "wind_speed": 25.0, "precipitation_prob": 2,
        "visibility": 8.0, "pressure": 995, "aqi": 130,
        "uv_index": 12, "description": "Extreme Heat",
        "icon": "01d", "country": "AE", "lat": 25.20, "lon": 55.27,
    },
    "default": {
        "temp": 28.0, "feels_like": 30.0, "humidity": 65,
        "wind_speed": 15.0, "precipitation_prob": 20,
        "visibility": 10.0, "pressure": 1013, "aqi": 80,
        "uv_index": 5, "description": "Mostly Sunny",
        "icon": "01d", "country": "XX", "lat": 0.0, "lon": 0.0,
    },
}
