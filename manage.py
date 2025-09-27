from fastapi import FastAPI
import uvicorn
from views.auth_view import auth_route
from views.app import transaction_router
app = FastAPI()

app.include_router(auth_route, prefix="/auth", tags=["Authenticate endpoints"])
app.include_router(transaction_router)


if __name__ == "__main__":
    uvicorn.run("manage:app", host="localhost", port=8000, reload=True)