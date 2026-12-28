item1_name = "Notebook"
item1_price = "4.99"
item1_qty = "2"

item2_name = "Pen Pack"
item2_price = "7.50"
item2_qty = "1"

item3_name = "Backpack"
item3_price = "34.99"
item3_qty = "1"

tax_rate = "0.075"   # 7.5% sales tax

print ("=" * 40)
print ("STORE RECEIPT")
print ("=" * 40)
item1_total = float(item1_price) * int(item1_qty)
print(f"{item1_name:<15} ${item1_price} x {item1_qty}  ${item1_total:.2f}")
item2_total = float(item2_price) * int(item2_qty)
print(f"{item2_name:<15} ${item2_price} x {item2_qty}  ${item2_total:.2f}")
item3_total = float(item3_price) * int(item3_qty)
print(f"{item3_name:<15} ${item3_price} x {item3_qty}  ${item3_total:.2f}")
print ("-" * 40)
print(f"{"Subtotal:":<30} ${sum([item1_total, item2_total, item3_total]):.2f}")
print(f"{"Tax (7.5%):":<30} ${sum([item1_total, item2_total, item3_total]) * float(tax_rate):.2f}")
print ("=" * 40)
print(f"{"TOTAL":<30} ${sum([item1_total, item2_total, item3_total]) * (1 + float(tax_rate)):.2f}")