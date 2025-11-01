kupyuralar = [100000,50000,20000,10000,5000,1000]
summ = int(input("Yechmoqchi bo`lgan summangizni kiriting(ming so`mdan):"))
if summ % 100 != 0:
    print("Iltimos, summani 1000 so`mga karrali qilib kiriting") 
else:
    print("\nKupyuralar taqsimoti:")

for kupyura in kupyuralar:

    soni = summ // kupyura
    if soni > 0:
        print(f"{soni} ta {kupyura} so`mlik") 
summ = summ % kupyura

if summ == 0:
    print("\n Pul muvaffaqiyatli taqsimlandi!")

