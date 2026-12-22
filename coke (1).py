amount=50
change_owed=0
while True:
    coin=int(input("Insert coin: "))
    amount-=coin
    if amount>0:
        print(f"Amount due: {amount}")
    if amount<=0:
        change_owed=-amount
        amount=0
        break
print(f"Amount due: {amount}")
print(f"Change owed: {change_owed}")