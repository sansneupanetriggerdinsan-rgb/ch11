#take input from user
rowSize = int(input("enter the number of rows:  "))
if rowSize%2==0 #conditions
halfDiamrow= int(rowSize/2)
else:
    halfDiamrow = int(rowSize/2)+1
space = halfDiamrow-1
#loop for uppper part
for i in range (1, halfDiamrow+1): #loop for rows
    for j in range(1, space+1): #loop for columns
        print (end="")
    space = space-1
    num=1
    for j in range (2*i-1):
        print(end=str(num))
    #increasmenting number at each column
    num = num + 1
    print()
space=1
#loop for lower part
for i in range (1, halfDiamrow): #loop for rows
    for j in range(1, space+1): #loop for columns
        print (end="")
    space = space+1
    num= 1
    for j in range(1,2*(halfDiamrow-i)):
        print(end=str(num)) #display result
    #increasmenting number at each column
    num = num+1
print()
    
