def ucln_oclit(a, b):
    r = a % b
    while r != 0:
        a = b
        b = r
        r = a % b
    return b

n = int(input("Nhập số hạng thứ nhất: "))
m = int(input("Nhập số hạng thứ hai: "))

print("Ước chung lớn nhất UCLN(",n,",",m,") = ",ucln_oclit(n,m))