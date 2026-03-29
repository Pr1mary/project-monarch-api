from pydantic import BaseModel
from datetime import datetime

class MyrepCustAccount(BaseModel):
  id:int
  cust_id:int
  label:str
  address:str
  created_at:datetime
  created_by:str