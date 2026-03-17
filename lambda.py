#ksh to $
ksh_to_usd=lambda  ksh: ksh/129
amount_kes=float(input("enter the amount in ksh:"))
amount_usd=ksh_to_usd(amount_kes)
print(f"{amount_kes} ksh = {amount_usd :.2f} usd")

#ksh to pounds
ksh_t0_pounds=lambda ksh: ksh/178
amount_kes=float(input("enter the amount in ksh: "))
amount_pounds=ksh_t0_pounds(amount_kes)
print(f"{amount_kes} ksh = {amount_pounds :.2f} pounds")

#cube of a number
cube=lambda x: x**3
print(cube(3))

#filter() for numeric conditions
numbers=[10,15,20,25,30]
above_20=list(filter(lambda x: x>20,numbers))
print(above_20)