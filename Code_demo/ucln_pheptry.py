def ucln_pheptru(a,b):
    while a!=b:
        if a>b:
            a = a - b
        else:
            b = b - a
    return a

n = int(input("Nhập số hạng thứ nhất: "))
m = int(input("Nhập số hạng thứ hai: "))

print("Ước chung lớn nhất UCLN(",n,",",m,") = ",ucln_pheptru(n,m))
    