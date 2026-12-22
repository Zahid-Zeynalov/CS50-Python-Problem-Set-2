sneak_case=None
while True:
    camel_case=input("Please enter anything in camelcase")
    if camel_case[0]==camel_case[0].capitalize():
        print("Please type correctly")
        continue
    else:
        break
for i in camel_case:
    if i==i.upper():
        index=camel_case.find(i)
        sneak_case=camel_case[:index] + "_" + camel_case[index:]
print(sneak_case)