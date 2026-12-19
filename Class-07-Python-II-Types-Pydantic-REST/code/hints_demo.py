def coupon(minutes_late: int, rate: int = 2) -> int:
    return minutes_late * rate

print(coupon("25")  )      # a string sneaks in from a form / an LLM
