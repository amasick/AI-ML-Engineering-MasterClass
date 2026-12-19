# # Here, we will see the 
# # difference between type hinting and 
# # type checking versus data validation, 
# # and how we do it. 

# def create_order(order_id: int, customer_name: str, items: list[str], total_amount: float) -> dict:
#     """Create an order dictionary with the given details."""
#     order=f"Creating order with ID: {order_id}, Customer Name: {customer_name}, Items: {items}, Total Amount: {total_amount}"
#     return {
#         "order_id": order_id,
#         "customer_name": customer_name,
#         "items": items,
#         "total_amount": total_amount
#     }



# # user1 = create_order(123, "Alice", ["item1", "item2"], "ninety nine point nine")  # This will not raise an error, but the total_amount is a string instead of a float
# # print(user1)






# # # data validation
# from pydantic import validate_call

# @validate_call
# def create_order(order_id: int, customer_name: str, items: list[str], total_amount: float) -> dict:
#     """Create an order dictionary with the given details."""
   
#     order=f"Creating order with ID: {order_id}, Customer Name: {customer_name}, Items: {items}, Total Amount: {total_amount}"
#     # if not isinstance(order_id, int):
#     #     raise ValueError("order_id must be an integer")
#     # if not isinstance(customer_name, str):
#     #     raise ValueError("customer_name must be a string")      
#     # if not isinstance(total_amount, float):
#     #     raise ValueError("total_amount must be a float")

#     return {
#         "order_id": order_id,
#         "customer_name": customer_name,
#         "items": items,
#         "total_amount": total_amount
#     }

# # sample api response
# response1 = {
#     "order_id": 123,
#     "customer_name": "Alice",
#     "items": ["item1", "item2"],
#     "total_amount": 99.99


# }

# # you're definf a room with lenght breadth and height
# def create_room(length: float, breadth: float, height: float) -> dict:
#     """Create a room dictionary with the given dimensions."""
#     return {
#         "length": length,
#         "breadth": breadth,
#         "height": height
#     }

# user1 = create_room(a,b,c)  # This will not raise an error
# print(user1)

# user1 = create_order(123, "Alice", ["item1", "item2"], 99.99)  # This will not raise an error, but the total_amount is a string instead of a float
# print(user1)



from typing import Literal
from pydantic import BaseModel, Field


class Complaint(BaseModel):
    order_id: str = Field(pattern=r"^TB-\d{4}$")  # order_id must start with "TB-" followed by 4 digits
    customer_name: str
    issue: Literal["delayed", "damaged", "wrong_item"]
    minutes_delayed: int =Field(default=0)
    refund_requested: bool = Field(default=False)


for data in [
    {"order_id": "TB-1234", "customer_name": "Alice", "issue": "delayed", "minutes_delayed": 30, "refund_requested": True},
    {"order_id": "TB-5678", "customer_name": "Bob", "issue": "damaged", "minutes_delayed": 0, "refund_requested": False},
    {"order_id": "TB-9012", "customer_name": "Charlie", "issue": "wrong_item", "minutes_delayed": 0, "refund_requested": True},
]:
    try:
        complaint = Complaint(**data)
        print(f"Complaint for order {complaint.order_id}: {complaint.issue}, minutes delayed: {complaint.minutes_delayed}, refund requested: {complaint.refund_requested}")
    except Exception as e:
        print(f"Error creating complaint for order {data['order_id']}: {e}")
    # complaint = Complaint(**data)
    # print(f"Complaint for order {complaint.order_id}: {complaint.issue}, minutes delayed: {complaint.minutes_delayed}, refund requested: {complaint.refund_requested}")