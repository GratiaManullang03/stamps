# Stamps Developer Recruitment — Mini Test

Solutions for the two mini tests provided as part of the Stamps Developer recruitment process.

---

## Project Structure

```
stamps/
├── arraylist/          # Task 1 — Small Program
│   ├── main.py
│   ├── image.png       # Sample output screenshot
│   └── README.md
├── forecast/           # Task 2 — Jakarta Weather Forecast
│   ├── main.py
│   ├── requirements.txt
│   ├── .env.example
│   ├── image.png       # Sample output screenshot
│   └── README.md
└── README.md           # This file
```

---

## Task 1 — Small Program (`arraylist/`)

Prints numbers from 100 down to 1 in a single horizontal line, with the following rules applied:

- **Prime numbers** are skipped entirely.
- Numbers divisible by **3** are replaced with `Foo`.
- Numbers divisible by **5** are replaced with `Bar`.
- Numbers divisible by **both 3 and 5** are replaced with `FooBar`.

### How to Run

```bash
python arraylist/main.py
```

No external dependencies required — Python 3 is sufficient.

---

## Task 2 — Jakarta Weather Forecast (`forecast/`)

Fetches and displays the 5-day weather forecast for Jakarta using the [OpenWeatherMap](http://openweathermap.org) API. Only one temperature reading per day is shown.

### Prerequisites

- Python 3
- A free API key from [OpenWeatherMap](https://openweathermap.org/api)

### Setup

```bash
cd forecast
pip install -r requirements.txt
cp .env.example .env
```

Open `.env` and replace the placeholder with your actual API key:

```
OPENWEATHER_API_KEY=your_api_key_here
```

### How to Run

```bash
python main.py
```

---

## Requirements

| Project    | Python | External Dependencies          |
|------------|--------|--------------------------------|
| arraylist  | 3.x    | None                           |
| forecast   | 3.x    | `requests`, `python-dotenv`    |
