from fastapi import FastAPI

from routers import customers, products, orders, auth


app = FastAPI() # Create the FastAPI application
app.include_router(customers.router)
app.include_router(products.router)
app.include_router(orders.router)
app.include_router(auth.router)



