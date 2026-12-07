# def calculate_sum(a,b): 
#     print(a+b)

# calculate_sum(10,20)
# calculate_sum(30,40)
# calculate_sum(50,60)

def calculate_tax(price, tax_rate): 
    return price*tax_rate/100

tax= calculate_tax(1000,15)
final_price= 1000+tax

print(final_price)