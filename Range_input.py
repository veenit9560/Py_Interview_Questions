# Range Input multiple numbers using for loop
n=int(input("Enter the number of elements: "))
a=[0]*n
for i in range(n):
    a[i]=int(input(f"Enter {i+1} Number = "))