print("Hello World")
a = 14
print(a)
b = 16 
print ("a+b=",a+b)
c = 20 
d = 16
print("a-b+c",a-b+c)
print(4*6)
print(20/6)
print(40//6)
print(42%6)
print("Navin's laptop")
print('Navin\'s"laptop"')
print('navin'+'navin')
print(10*' navin')
print(r'c:\docs\navin')
print(a+7)
print(b+188)
print(a)
name = "sapna"
print(name)
print(name+' saini')
print(name[0])
print(name[2])
print(name[-4])
print(name[3])
print(name[-1])
print(type(name))
print(len(name))
print(name[0:])
print('my '+name[0:3])
nums = [25,12,4,67,9]
print(nums)
print(nums[0])
print(nums[4])
print(nums[2:])
print(nums[-1])
print(nums[-5])
names = ['sapna','radha','baby','geeta','sukhrita','shrutkirat']
print(type(names))
print(len(names))
print(names[0:])
print(names[1])
print(names[2])
print(names[3])
print(names[-1])
print(names[-3])
mil = [nums , names]
print(mil)
nums.append(45)
print(nums)
print()
nums.insert(2,77)
print(nums)
nums.remove(45)
print(nums)
nums.pop()
print(nums)
del nums[2:]
print(nums)
nums.extend([12,45,67,88,99])
print(nums)
print(min(nums))
print(max(nums))
print(sum(nums))
nums.sort()
print(nums)
tup = (21,36,4,54)
print(tup)
tup1 =(1,)
print(tup1)
tup2 = (1)
print(tup2)
print(tup+tup1)
print(type(tup2))
print(tup[0])
print(tup[-1])
print(tup[2])
s = {22,45,84,96,34,34}
print(s)
print(type(s))
dic = {1:"sapna",2:"akshita",3:"priya",4:"neha",5:"aradhya"}
print(dic)
print(dic[4])
print(dic[1])
print(dic[3])
print(dic.get(1))
print(dic.get(1,'not found'))
print(dic.get(6,'not found'))
keys = ['navin','kiran','harsh']
values = ['python','java','js']
data = dict(zip(keys,values))
print(data)
print(data['kiran'])
data['monika'] = 'cs'
print(data)
prog = {'js':'Atom','cs':['python','sublime']}
print(prog['cs'][1])
num1 = 4
print(id(num1))
num2 = num1
print(num2)
print(id(num2))
print(id(4))
num1 = 5
print(id(num1))
print(id(num2))
PI = 3.14
print(PI)
PI = 3.15
print(type(PI))
n = 12
print(type(n))
n = 8.0
print(type(n))
n = 6+2j
print(type(n))
n = 'NO'
print(type(n))
a = 13
b = float(a)
print(a)
print(b)
a = 13.6
b = int(a)
print(b)
k = 4
print(complex(b,k))
print(b<k)
print(int(True))
print(int(False))
print(list(range(2,10,2)))
print(list(range(3,10,3)))
print(tuple(range(3,10,3)))
print((range(3,10,3)))
print(set(range(3,10,3)))
print(bin(25))
print(0b0101)
print(oct(25))
print(hex(25))
print(hex(10))
print(0xf)
print(65)
print( 12&13)
print( 12 |13)
print( 12^1)
print( ~12)
import math 
z = math.sqrt(16)
print(z)
print(type(z))
print(math.floor(6.8))
print(math.ceil(6.8))
print(math.pow(2,3))
print(math.pi)
print(math.e)
import math as m 
print(m.sqrt(25))
#
a = 10
b = 20
temp = a
a = b
b = temp
print(a)
print(b)
a = 40 
b = 50
a = a+b
b = a-b
a = a-b
print(a)
print(b)
a = 2
b = 4
a,b = b,a
print(a)
print(b)
a  = 3
b =  4
a = a^b
b = a^b
a = a^b
print(a)
print(b)
x = int (input("Enter 1st num: "))
y = int (input("Enter 2nd num: "))
z = x+y
print("Sum is: ",z)
ch = input("Enter your char: ")
print(ch)




