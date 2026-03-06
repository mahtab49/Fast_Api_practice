from fastapi import FastAPI

app = FastAPI()


@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.get("/meet")
async def meet():
    return {"message": "Mahtab hassan"}


# Path parameters

@app.get("/users/{user_id}")
async def get_user(user_id: int):
    return {"Squares": user_id ** 2}


@app.get("/name/{item_name}")
async def root_user(item_name: str):
    return {"Message ": f"Hello, {item_name}!"}


# query parameter

# value passed after ? in url
# query parameter used for 1.searching 2.pagination 3.sorting 4.filtering 5.optional values

fake_items = ["apple", "banana", "cherry", "blueberry"]


@app.get("/items")
async def get_items(skip: int = 0, limit: int = 3):
    return fake_items[skip:skip + limit]


@app.get("/search")
async def search_items(q: str = "all"):
    if q == "all":
        return {"Items": fake_items}
    result = [i for i in fake_items if q.lower() in i]
    return {"Items": result}


# @app.get("/search")
# def search(q: str = "all"):
#
#     if q == "all":
#         return {"results": fake_items}
#
#     results = [i for i in fake_items if q.lower() in i]
#
#     return {"results": results}
products = [{
    "name": "mobile", "category": "electronics"
},
    {
        "name": "shirt", "category": "cloths"},
    {
        "name": "computer", "category": "electronics"},
]


@app.get("/products")
async def get_products(category: str = None):
    if category:
        return [p for p in products if p["category"] == category]
    return products
