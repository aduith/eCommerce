from fastapi import FastAPI
from routers import favorites
from routers import auth, products, cart, orders, settings
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# {origins = ["http://localhost:5173", "http://127.0.0.1:5173"]}
origins = [ "http://localhost:4200", ]

app.add_middleware (
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(products.router)
app.include_router(cart.router)
app.include_router(orders.router)
# app.include_router(cart.router)
app.include_router(settings.router)
app.include_router(favorites.router)
