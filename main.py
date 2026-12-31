from fastapi import FastAPI
from mockData import products

app=FastAPI()

@app.get("/")
def home():
    return "Welcome to FasTAPI Series !"

@app.get("/products")
def get_products():
    return products

@app.get("/contact")
def contact():
    return "You can connect us any time! "


