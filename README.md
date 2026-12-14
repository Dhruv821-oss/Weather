# AccuWeather Terminal App

A small Python command-line app that asks for a city and country, then prints its current weather using the AccuWeather API.

## 1. What it does

1. Prompts for a location, for example `Lucknow, India`.
2. Searches AccuWeather's Locations API for that place.
3. Reads the returned location key.
4. Uses that key to request current weather conditions.
5. Prints the condition, temperature, RealFeel temperature, humidity, wind speed and observation time.

This project retrieves **current conditions only**. It does not request a forecast.

## 2. Project files

```text
accuweather_terminal_app/
├── weather.py       # Main application and API flow
├── requirements.txt # Python dependencies
├── .env.example     # Example environment-variable file
├── .gitignore       # Keeps secrets and virtual environments out of Git
└── README.md        # Setup and code-flow documentation
```

## 3. Get an AccuWeather API key

1. Create or sign in to an account at https://developer.accuweather.com/.
2. Open your developer dashboard / subscription page.
3. Create or select an API subscription and copy its API key.
4. Check that your subscription includes the Locations and Current Conditions endpoints and that you have remaining requests.

Keep the key private. Do not paste it into `weather.py` or commit it to GitHub.

## 4. Setup

Use Python 3.9 or newer.

### Windows (PowerShell)

```powershell
cd accuweather_terminal_app
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

Open `.env` and replace `paste_your_api_key_here` with your real API key:

```env
ACCUWEATHER_API_KEY=your_real_api_key
```

### macOS / Linux

```bash
cd accuweather_terminal_app
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Then edit `.env` and add your real API key.

## 5. Run

```bash
python weather.py
```

Example interaction:

```text
ACCuweather - Terminal Weather
Which city and country do you want to know the weather of? Lucknow, India

CURRENT WEATHER
------------------------------
Location   : Lucknow, India
Condition  : [live response from AccuWeather]
Temperature: [live value] °C
Feels like : [live value] °C
Humidity   : [live value]%
Wind       : [live value] km/h
Observed   : [observation timestamp]
------------------------------
AccuWeather: [link]
```

The bracketed values above are placeholders; actual values are supplied by the API when you run the app with a valid key and internet access.

## 6. Whole code flow

### A. `main()` — starts the program

- Prints the app title.
- Asks the user for `City, Country`.
- Stops early if the input is empty.
- Loads the API key, finds the location and requests its weather.
- Handles common network and API errors without displaying a Python traceback.

### B. `get_api_key()` — reads the secret

- `load_dotenv()` loads variables from `.env`.
- `os.getenv("ACCUWEATHER_API_KEY")` reads the key.
- If the key is missing, the app prints an instruction and exits.

### C. `api_get()` — shared HTTP helper

- Builds the URL from the AccuWeather base URL and endpoint path.
- Sends the API key in the `Authorization: Bearer ...` header.
- Uses a 15-second timeout.
- Checks common API errors (401, 403 and 429), then checks other HTTP errors.
- Returns the decoded JSON response.

### D. `find_location()` — city to location key

Request:

```text
GET /locations/v1/search?q=Lucknow%2C+India
```

AccuWeather returns matching locations. Each result includes a unique `Key`, plus city and country information. The app prefers an exact country-name match when one is returned; otherwise it uses the first search result.

### E. `show_weather()` — location key to weather

Request:

```text
GET /currentconditions/v1/{locationKey}?language=en-us&details=true
```

The response is a list of current observations. The app uses the first observation and reads its weather text, metric temperature, RealFeel temperature, relative humidity, metric wind speed, local observation time and AccuWeather link.

### F. Error handling

The app handles missing API keys, invalid/unauthorised keys, subscription restrictions, request limits, timeouts, connection failures and other HTTP/API errors.

## 7. API endpoints used

- Location search: `https://dataservice.accuweather.com/locations/v1/search`
- Current conditions: `https://dataservice.accuweather.com/currentconditions/v1/{locationKey}`

Official documentation:

- Location search: https://developer.accuweather.com/core-weather/text-search
- Current conditions: https://developer.accuweather.com/core-weather/location-key-currentconditions
- Authentication: https://developer.accuweather.com/documentation/authentication

## 8. Troubleshooting

- **API key missing:** Make sure `.env` is in the same folder as `weather.py` and contains `ACCUWEATHER_API_KEY=...`.
- **401:** Check that the API key is correct and active.
- **403:** Check your subscription and endpoint access.
- **429:** You may have reached your request quota; wait or review your plan.
- **No location found:** Try a clearer spelling or include the country, e.g. `Paris, France`.
- **Network error:** Check your internet connection.

## 9. Security

`.env` is excluded by `.gitignore`. Commit `.env.example`, but never commit `.env` or your actual API key.
