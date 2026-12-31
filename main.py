from fastapi import FastAPI, Request
from mockData import products
from dtos import ProductDTO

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

#Query parameters
@app.get("/greet")
def greet_user(request:Request):
    query_params=dict(request.query_params)
    print(query_params)
    return{
        "greet":f"Hello {query_params.get("name")}, how are you? Your age is {query_params.get("age")}"
    }

## different types of HTTP methods
# how to validate data
@app.post("/create_products")
def create_products(data: ProductDTO):
    product_data = data.model_dump()
    products.append(product_data)

    return {
        "status": "product created successfully",
        "data": product_data
    }

@app.put("/update_product/{product_id}")
def update_products(product_id: int, product_data: ProductDTO):
    for index, oneProduct in enumerate(products):
        if oneProduct.get("id") == product_id:
            products[index] = product_data.model_dump()

            return {
                "status": "product updated successfully",
                "product": products[index]
            }

    return {
        "status": "product not found and could not be updated"
    }

@app.delete("/delete_product/{product_id}")
def delete_product(product_id: int):
    for index, oneProduct in enumerate(products):
        if oneProduct.get("id") == product_id:
            deleted_product = products.pop(index)

            return {
                "status": "product deleted successfully",
                "product": deleted_product
            }

    return {
        "status": "product not found and could not be deleted"
    }
    



