son1 = int(input("1-sonni kiriting"))
son2 = int(input("2-sonni kiriting"))
if son1>=son2: 
    print(f"engkatta son {son1}")
else:
            print(f"eng katta son {son2}")

age = int(input("yoshingizni kiriting: "))
if  age==18:
    print("siz balog'at yoshiga yetgansiz")
else:
    print("siz balog'at yoshiga yetmagansiz ")      
num = int(input("son kiriting:  "))
num1 = int(input("son kiriting:  "))
if num>0 and num1>0:
    print("true son musbat")
else:      
    print("false son musbat emas")

name = input("ismingizni kiriting: ").lower().strip()
age = int(input("yoshingizni kiriting:  "))
if name=="ali" and age==18:
    print("Xush kelibsiz ali")
else:
    print("siz kiritgan malumotlar xato")    

urta = int(input("sonni kiriting:  "))
if urta<=1 or urta<3 or urta<5: 
    print("bu tug'ri")
else:
    print("bu urta qiymat emas")    
