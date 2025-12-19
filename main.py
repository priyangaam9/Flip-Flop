#Write a program to check whether the given tuple - (1,2,3,3,2,1) is a palindrome or not. 
# If it's a palindrome, then it is the same after being reversed

tuple_1 = (1,2,3,3,2,1)
if tuple_1== tuple_1[::-1]:
    print("palindrome")
else:
    print("not palindrome")