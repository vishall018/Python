tup= (1,2,3,'Ram',)
tup1=(1)
tup2=(1,)
print(tup)
print(type(tup))
print(type(tup1))
print(type(tup2))

#cannot be altered once it is created
#tup[3] = 2
tup = (1,2,3)
n1,n2,n3=tup
print(n1+n2+n3)


tuplx = ('a','n','u')
name = '*'.join(tuplx)
print(name)

#tuple to list
l1= list(tuplx)
l1.remove('a')
print(l1)