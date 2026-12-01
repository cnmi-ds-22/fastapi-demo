from fastapi import FastAPI
import pandas as pd
from sklearn.datasets import load_iris


# App Constructor
app = FastAPI()


# Decorator specifies the "endpoint" for this function. We can call it by making a GET request to http://{api_url}/
@app.get("/")
def welcome() -> str:
    """Returns a welcome greeting for the root endpoint"""

    return "Welcome to FastAPI"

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
def fetch_data(format = None):
    """
    Load the iris dataset. Return the data in a format specified by user, defaults to CSV .
    """

    iris = load_iris(as_frame=True)
    df = iris.frame
    df["target"] = df["target"].map(dict(enumerate(iris.target_names)))

    # Cleanup column names
    df.columns = [ x.replace(" ", "") for x in df.columns]
    df.columns = [ x.replace("(cm)", "") for x in df.columns]

    match format:
        case "json":
            data = df.to_json()
        case "xml":
            data = df.to_xml()
        case _:
            data = df.to_csv()

    return data
