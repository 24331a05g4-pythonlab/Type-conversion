print("Converting strings to float")
x=input("Enter first data: ")
y=input("Enter second data: ")
result=x+' '+y
print('sum of given data before typeconversion:',result)
a=float(x)
b=y
sum= a+float(b)
print('sum of given data after typeconversion:',sum)

print('converting float to integer')
num1=float(input("Enter a floating number: "))
num2=float(input("Enter another floating number: "))
result=int(num1)+int(num2)
print('sum of enetered data after typeconversion:',result)

print('converting float and integer to strings')
float_data=float(input('Enter a float number:'))
int_data=int(input('Enter an integer:'))
p=str(float_data)
q=str(int_data)
print('float after converting to string:',p,type(p))
print('int after converting to string:',q,type(q))