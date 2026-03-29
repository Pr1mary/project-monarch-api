from fastapi import FastAPI
from dotenv import load_dotenv
load_dotenv()



from router.health_router import router as health_router
from router.bill_router import router as bill_router

app = FastAPI()

app.include_router(health_router, prefix="/api/v1")
app.include_router(bill_router, prefix="/api/v1/bill")