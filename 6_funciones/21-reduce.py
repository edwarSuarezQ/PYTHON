#los reduce:

from functools import reduce

numers = [1,2,3,4,5]

resultado =  reduce(lambda x,y: (x + y) * 2,numers)
print(type(reduce))
print(type(resultado))
print(resultado)