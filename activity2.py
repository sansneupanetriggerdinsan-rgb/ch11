#take input from user
rows=int(input("please enter the total numberr of rows : "))
number = 1 #initialised by 1

print("floyd's triangle")
#outter loop for number of rows
for i in range(1, rows +1):
    #inner loop for number of colours
    for j in range(1, i+1):
        #display result
        print(number, end='')
        number = number + 1
    print ()