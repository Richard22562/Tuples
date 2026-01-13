def palindrome(r):
    e=len(r)-1
    s=0
    while (s<e):
        if (r[s]!=r[e]):
            return False
        s+=1
        e-=1
    return True
List=[]
L=int(input("Enter length of your word:"))
for i in range(L):
    x=input("Enter the element:").lower()
    List.append(x)
r=tuple(List)
if (palindrome(r)):
    print("The tuple is a palindrome")
else:
    print("The tuple is not a palindrome")