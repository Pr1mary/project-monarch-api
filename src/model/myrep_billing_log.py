from pydantic import BaseModel
from datetime import datetime, date
from .myrep_cust_account import MyrepCustAccount

class MyrepBillingLog(BaseModel):
  id:int
  cust_acc:MyrepCustAccount
  period_month:int
  period_year:int
  inv_date:date
  due_date:date
  total_amount:int
  created_at:datetime
  created_by:str
  updated_at:datetime
  updated_by:str