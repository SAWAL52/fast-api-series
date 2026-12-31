from fastapi import FastAPI
from mockData import products

app=FastAPI()

@app.get("/")
def home():
    return "Welcome to FasTAPI Series !"

@app.get("/products")
def get_products():
    return products

#Path parameters
@app.get("/products/{product_id}")
def get_one_product(product_id:int):

    product=None
    for oneProduct in products:
        if oneProduct.get("id")==product_id:
            return oneProduct
        
    return {
        "error":"product not found for this id."
    }



@app.get("/contact")
def contact():
    return "You can connect us any time! "


