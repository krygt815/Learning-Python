#1step.py

product_name= input("enter the product name:  ")
price= float(input("enter the price: "))
number= int(input("enter the number: "))

#2step %10 discount
total= price*number
discounted_price= total*0.90

#results.py
print(f"{product_name} discounted_rates_for:{discounted_price:.2f} DOLAR")
