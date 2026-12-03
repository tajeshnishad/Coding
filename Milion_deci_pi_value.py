from decimal import Decimal,getcontext
getcontext().prec = 10000
result = Decimal(22)/Decimal(7)
print(result)