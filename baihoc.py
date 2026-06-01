def adđ(a,b,c):
    1 = a+b # thấy nó đang thực hiện hai phép tính
    # nhưng không ảnh hưởng đến kích thước của dữ liệu đầu vào 
    s2 = s1+c
    return s2
# T(n) = 5 => 0(1)
# thời gian thực hiện không phục thuộc vào kích thước dữ liệu đầu vào 
# 0(n)
def sun (n):
    s = 0
    for i in range(1, n+1):
        s += i
        return s 
