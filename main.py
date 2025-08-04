
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class TokenData(BaseModel):
    name: str
    symbol: str
    supply: int

@app.post("/create-token")
async def create_token(token: TokenData):
    # Simulate token creation and 0.1 SOL fee payment
    return {"message": f"Token {token.name} ({token.symbol}) with supply {token.supply} created successfully. Fee of 0.1 SOL sent to 6yvBXYpKXYu8Y8yaW7Ti52i1cyfNWF1oTMrFgmDmRhhf"}
