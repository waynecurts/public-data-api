from fastapi import FastAPI

app = FastAPI(
    title="Public Data API",
    description="REST API exposing publicly available datasets",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "message": "Welcome to the Public Data API",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {"status": "ok"}
COUNTRIES = [
    {"name": "Nigeria", "capital": "Abuja", "population_millions": 227},
    {"name": "Ghana", "capital": "Accra", "population_millions": 34},
    {"name": "Kenya", "capital": "Nairobi", "population_millions": 55},
    {"name": "South Africa", "capital": "Pretoria", "population_millions": 60},
]


@app.get("/countries")
def list_countries(min_population: int | None = None):
    """
    Return a list of African countries.
    Optionally filter by minimum population (in millions).
    """
    if min_population is not None:
        return [
            country for country in COUNTRIES
            if country["population_millions"] >= min_population
        ]

    return COUNTRIES
