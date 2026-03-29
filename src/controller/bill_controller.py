
from util.db import DbConn

class BillController:
  
  def __init__(self, db: DbConn):
    self.db = db

  def getCurrentInv(cust_id: str):

    qy_str = '''
    select mca.id as cust_id, , blog., plog.*
    from myrep_billing_log as blog
    join myrep_cust_account mca
    on blog.cust_acc_id = mca.id
    left join myrep_payment_log plog
    on blog.id = plog.bill_log_id 
    where mca.cust_id = '2169936'
    order by inv_date desc
    limit 1;
    '''
