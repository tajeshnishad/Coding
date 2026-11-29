# 1) Toll plaza vehicle classifier
vehicles = ['car', 'truck', 'bike', 'bus', 'auto']
for vehicle in vehicles:
    vehicle.lower()
    if vehicle == 'car':
        print(f"\n{vehicle.title()} uses Fastlane and you have to pay Rs80/-")
        
    elif vehicle == 'bike':
        print(f"{vehicle.title()} uses Two Wheeler lane and you have to pay Rs30/-")

    elif vehicle == 'auto':
            print(f"{vehicle.title()} uses Three Wheeler lane and you have to pay Rs30/-")

    else:
        print(f"{vehicle.title()} uses Heavy Vehicle Lane and you have to pay Rs150/-")

print("\n")

# 2) E-Commerce Dynamic Bill Geneator
def calculate_order_total(subtotal,*extra_fees,discount_pct = 0):
    fees = 0
    for ext_fees in extra_fees:
        fees += ext_fees
    subtotal_fees = subtotal+fees
    Total = (subtotal_fees) - (subtotal_fees*discount_pct/100)
    return Total

Order_1 = calculate_order_total(1200,50,30,20)
print(f"Order 1 Total: Rs{Order_1}")

Order_2 = calculate_order_total(2500,100,50,discount_pct=15)
print(f"Order 2 Toatl: Rs{Order_2}")

print("\n")

# Warehouse inventory Tracker
class WarehouseBay:
    def __init__(self,bay_id,capacity,current_stock=0):
        self.bay_id = bay_id
        self.capacity = capacity
        self.current_stock = current_stock

    def add_crates(self,count):
        self.count = count
        if count + self.current_stock < self.capacity:
            print(f"Added {count} crates. Current stock: {count}")

        else:
            print(f"Exceeds bay capacity! Available space: {self.capacity - self.current_stock}")
        self.count = self.capacity - count

    def dispatch_crates(self,count):
        if count > self.current_stock:
            print(f"Insufficient stock to dispatch!")
        else:
            print(f"Dispatched {count} crates. Remaining stock: {self.current_stock}")

    def check_status(self):
        print(f"Bay:{self.bay_id}|Stock:{self.current_stock}|Free Space: {self.current_stock}")

bay = WarehouseBay('B-101',500)
print(f"Bay: {bay.bay_id} initialized with the capacity {bay.capacity}")

bay.add_crates(300)
bay.add_crates(250)

print("\n")

# 4) Candidate scorecard cleaner 
applicants = ['  rahul ', ' PRIYA', 'aman  ', 'SNEHA  ']
verified_roster = {}
value = False
verified_roster['keys'] = value
appli = []
# for applicant in applicants: