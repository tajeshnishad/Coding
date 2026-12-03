from decimal import Decimal,getcontext
getcontext().prec = 1000000

result = Decimal(22)/Decimal(7)
print(result)

from decimal import Decimal,getcontext
getcontext().prec = 100

results = Decimal(100)/Decimal(11)
print(results)