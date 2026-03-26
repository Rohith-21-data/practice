from fastapi import FastAPI
import pandas as pd

app = FastAPI()

# Root endpoint
@app.get("/")
def read_root():

    df = pd.read_csv("db/Automobile.csv")

    car_names = df["name"].tolist()
    return {"car_names": car_names}


@app.get("/car-prices")
def read_car_prices():
    df = pd.read_csv("db/Automobile.csv")
    car_prices = df[["name", "mpg"]].to_dict(orient="records")
    return {"car_prices": car_prices}

@app.get("/car-details")
def read_car_details(x: str = None):
    df = pd.read_csv("db/Automobile.csv")
    if x:
        df = df[df["name"] == x]
    car_details = df[["name", "mpg", "cylinders", "horsepower"]].to_dict(orient="records")
    return {"car_details": car_details}