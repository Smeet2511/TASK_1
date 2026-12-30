p=int(input("principal amount: "))
r=int(input("rate of interest: "))
t=int(input("time in years: "))
si=(p*r*t)/100
print("Simple interest is:", si)
total_amount=p+si
print("Total amount is:", total_amount)