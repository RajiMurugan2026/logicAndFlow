a=int(input("Enter No1: "))
b=int(input("Ënter No2:"))
op=str(input("Enter the operation to be done: (+,-,*,/) "))
if op=="+":
    res=a+b
    print(f"{a}{op}{b}={res}")
elif op=="-":
    res=a-b
    print(f"{a}{op}{b}={res}")
elif op=="*":
     res=a*b
     print(f"{a}{op}{b}={res}")
elif op=="/":
    res=a/b
    print(f"{a}{op}{b}={res}")
else:
    print("Not a recognized operation!")
if res>0:
    print("Positive")
elif res<0:
    print("Negative")
else:
    print("Zero")