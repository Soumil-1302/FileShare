#Method 1
a = "1011"
print("Binary String:", a)
print(int(a,2)) #This converts the binary string to a decimal integer using base 2

#Method 2
num = [1,0,1,1]
result = 0
for i in range(len(num)):
    result = result*2 +num[i]
print(result)
