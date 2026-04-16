jt=int(input("berapa jam tidur: "))
jb=int(input("berapa kali terbangun: "))

n=0

if jt>=7:
    n=n+2
elif jt>=5:
    n=n+1

if jb==0:
    n=n+2
elif jb<=2:
    n=n+1

if n>=4:
    print("tidur baik")
elif n>=2:
    print("tidur cukup")
else:
    print("tidur buruk")