# a=10;b=5;c=3
# shortCircuit using 'and'
# print(a>b and a>c)
# print(a<b and a<c)

# shortCircuit using 'or'
# print(a>b or a>c)
# print(a<b or a<c)

#Non-Boolean Condition
# print(5 and 10)
# print(5 and 0)
# print(0 and 10)
# print(5 or 10)
# print(0 or 10)


 #Decimal to Binary conversion
# print(format(a,"b")) #Binary of 10=1010
# print(format(14,"b")) #Binary of 14=1110
# print(format(25,"b")) #Binary of 25 =11001
# a=10
# print(bin(a))
# print(a.bit_length())

# Bitwise Operators
# a=10 #1010
# b=13 #1101
# print(10 & 13)   # '&' (AND) Operator
# print(format(8,'b')) # 1000
# print(10 | 13)  # '|'(OR) Operator
# print(format(15,'b')) #1111
# print(a^b) # '^'(XOR) operator
# 1010 ^ 1101 = 111  =>  10^13=7
# print(a<<1) #20 ,(a>>n => a/(2^n)) ,right sifting by 1, it's doubling the value of 'a'
# print(a>>1) #5  ,(a<<n => a*(2^n)) ,left shifting by 1,it's become half of the number

# Chaining comparison
a=5
b=a
c=7
d=10
# print(a<b and b<c)
# print(a<b<c)
#
# print(a==b and b<c )
# print(a==b<c)

# print(a>b and b<c and c> d)
# print(a>b<c> d)

# is and is not:
if b is a:
 print('b is a')
x=25
y=x
if x is y:
  print('x is y')

a='hello'
b='hello'
if a is b:
 print('a is b')
 print(id(a))
 print(id(b))

