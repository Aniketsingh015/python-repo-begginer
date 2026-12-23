s="  hello world  "

a=len(s)
print (a)

print(s.upper(),s)
print(s.title())
print(s.capitalize())
print(s.lstrip())
print(s.rstrip())
print(s.strip())


name="Lets have fun"

print (name.find("fun"))
print(name.replace("fun","no"))


#slipting
text="Apples,Bananas,Pineapples"
print (text.split(",")) #this line will convert them to list 
print(",".join(["apples,banana,pineapples"]))