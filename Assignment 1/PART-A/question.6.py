cost_price=float(input("enter your cost price:"))
selling_Price=float(input("enter your selling price:"))
if cost_price < selling_Price:
    profit=selling_Price-cost_price
    print("profit:",profit)
elif cost_price>selling_Price:
    loss=cost_price-selling_Price
    print("loss:",loss)
else:
    print("no loss:","no profit:","amount equal")
    
