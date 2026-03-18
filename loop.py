#what is loop
# a loop  is uesd to repeat a block of code multiple
#times until a conidtion is met.

#types of loop in python 
#1.for loop
#used when we known how many times we want to repeat.
#synatx
#for variable in sequence:
#code

#Range() function is  commmly used to generate a 
# sequence of numbers.

#  range comes with 3 parameters:
#1.star(inclusive)
#2.stop(exclusive)
#3.step(optional,default is 1)
#range(start, stop-1, stop)
#ex:
# for i in range(1,6):
#print(i)

#key points :
#range(start, stop) generates

#while loop
#used when we repeat until  a condition become false
#synatx
#while condition
# #code

#ex:
i = 1
while i <= 5:
    print(i)
    i +=1

#loop control statemnet
#1. break
#stop the loop immediately
#ex:
for i in range (1,6):
    if i == 3:
        break
    print(i)
#2.continue
#skips current iteration
for i in range(1,6):
    if i == 3 :
        continue
    print(i)

#3.pass
#does nothing(placeholder)
for i in range(5):
    pass

#task1:
for i in range (1,11):
    print(i)
#task2: print even number 1 to 20 
for i in range(2,21,2):
 print(i, end=' ')

#task3: print odd number 1 to 15
for i in range (1,16,2):
 print(i, end=' ')

 #task ascending
 #for i in range (1,16,2):
 #print(i, end=' ')

#task 4 print the character of the string
text = "Python"
for char in text:
  print(char)

#task 5 print all items in the list
data = ["janvi","riya","giya"]
for  items in data:
  print(items)

#task 6 find the sum of numbers from 1 to 10
Sum = 0
for i in range(1, 11):
  Sum += i
print(Sum)

#task 7  multiplication table
for i in range(1, 11):
  print(f"5 x {i} = {5 * i}")

 # task 8 : count  how many vowel are in a string
text = "hello world"
vowels= "aeiouAEIOU"
count = 0
for char in text:
  if char  in vowels:
    count += 1
  print(f"number of vowels: {count}")
  
# task 9 print  numbers is reverse order from 10 to 1
for i in range(10,0,-1):
 print(i)

#task 10 print square of number 1 to 5
for i in range(1,6):
  print(i ** 2)