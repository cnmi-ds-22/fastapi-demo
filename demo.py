from fastapi import FastAPI
import pandas as pd
from sklearn.datasets import load_iris


# App Constructor
app = FastAPI()


# Decorator specifies the "endpoint" for this function. We can call it by making a GET request to http://{api_url}/hello-world
@app.get("/hello-world")
def hello_world() -> str:
    """
    Function that simply returns "Hello World" when called 
    """
    
    return "Hello World"

@app.get("/add-two-numbers")
def add_two_numbers(a: int | float, b: int | float) -> int | float:
    """
    Given two ints or floats, returns their sum
    """
    
    return a + b


@app.get("/iris-data")
def fetch_data():
    """
    Load the iris dataset. Grab the first row, return as a json object.
    """

    iris = load_iris(as_frame=True)
    df = iris.frame
    df["target"] = df["target"].map(dict(enumerate(iris.target_names)))

    data_json = df.iloc[0].to_json()
    return data_json
