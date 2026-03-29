from fastapi import APIRouter

router = APIRouter()

@router.get("/health")
async def health():
  return {
    "status": True,
    "message": "Server is running!"
  }

@router.get("/")
async def root():
  return {
    "message": "Hello, world!"
  }
