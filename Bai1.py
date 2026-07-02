def check(x,y):
    z = x*y
    if z <= 1000:
        return z
    else:
        return x+y

case1 = check(20,30)
print('ket qua TH1 la:',case1)
case2 = check(30,40)
print('ket qua TH2 la:',case2)
