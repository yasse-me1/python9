#1
for i in range (1,21,1):
    print(i)

#2
yigindi = 0
for i in range(5):
    son = int(input(f"{i+1}-sonni kiriting: "))
    yigindi += son
print("Yig'indisi:", yigindi)

#4
matn = input("Matnni kiriting: ")
unlilar = "aieouo'"
for harf in matn:
    if harf in unlilar:
        print(harf, end="")
print()
#4
n = int(input("Sonni kiriting: "))
fak = 1
for i in range(1, n+1):
    fak *= i
print("Faktoriali:", fak)
#5
list1=[1,3,8,-6,4]
for qol in list1:
    if qol>0:
        print(f'manfiy son {qol}')


