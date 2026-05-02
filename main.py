empty=()# empty tuple
numbers=(12,21,1,3,9,0,87,6,5.43,2)
words=("john","penguin","lazarus","end")
mixed=(23,"Hen","true",43.43)

print(mixed)
print(numbers)
print(words)
print(empty)

print(mixed[3])
print(numbers[4])
print(mixed[3])
print(empty)


print("Numbers:")
for n in numbers:
    print(n)

print("words:")
for x in words :
    print (x)

print("mixed:")
for r in mixed :
    print(r)