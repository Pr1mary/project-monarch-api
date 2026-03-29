from pydantic import BaseModel
from datetime import datetime, date
from .myrep_cust_account import MyrepCustAccount
from .myrep_billing_log import MyrepBillingLog

class MyrepPaymentLog(BaseModel):
  id: int
  cust_acc: MyrepCustAccount
  period_month: int
  period_year: int
  payment_date: date
  total_amount: int
  bill_log: MyrepBillingLog
  created_at: datetime
  created_by: str