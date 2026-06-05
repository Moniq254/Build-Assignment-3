products=("TV","Laptop","Phone","Laptop")
print(products)
devices={"Scanner","Printer","headphones"}
devices.add("Keyboard")
print(devices)
devices.update(["Mouse","speaker"])
print(devices)

products={
    "name": "Smartwatch",
    "price":1000,
    "brand":"Oraimo"
}
print(products)
products["price"]=2000
print(products)
products["stock"]=40
print(products)

user_age=18
if user_age>=18:
    print("you are an Adult")
else:
    print("you are a minor")
    
marks=100
if marks>=80:
    print("Grade A")
student_marks=100
has_79=True
if student_marks>=60 and has_79:
    print("Grade B")
marks=59
if marks<60:
    print("Grade c")

for num in range(1,10):
    print(num)

for x in range(15):
    if x==3:
        continue
    print(x)  

for num in range(10):
    if num==8:
        break
    print(num)   

