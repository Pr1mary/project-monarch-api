from fastapi import APIRouter
from controller.bill_controller import BillController

router = APIRouter()
bill_controller = BillController()

@router.get("/current/{acc_num}")
async def currbill(acc_num: str):
  return {
    "data": {
      "account_number": acc_num
    }
  }

@router.patch("/label")
async def patchLabel():
  return {
    "status": True,
    "message": "Server is running!"
  }