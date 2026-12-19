from dataclasses import dataclass, field

@dataclass
class Order:
    order_id:str
    promised_min:int
    secret_key:str=field(repr=False,default="")
    actual_min:int | None=None
    

    # def __init__(self, order_id:str, promised_min:int, actual_min:int | None=None, secret_key:str=""):
    #     self.order_id = order_id
    #     self.promised_min = promised_min
    #     self.actual_min = actual_min
    #     self.secret_key = secret_key

    # def __repr__(self):
    #     return f"Order(order_id={self.order_id}, promised_min={self.promised_min}, actual_min={self.actual_min}, secret_key={self.secret_key})"
    

    def delay(self):
        return 0 if self.actual_min is None else max(0,self.actual_min-self.promised_min)

o1= Order("TB-1234",promised_min=30,actual_min=55,secret_key="skisdds")
time=o1.delay()
print(f"Order {o1.order_id} was delayed by {time} minutes.")
print(o1)


