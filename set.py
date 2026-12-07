#SET 
companies = {'GOOGLE', 'CELEBAL','AMAZONE', 'CELEBAL'}
print(companies)

#list to set
list = [12,40,25,42,98,25]
set = set(list)
print(set)

#operation and type
set.clear()
print(set.clear())
print(type(set))

#len,max,min
print(len(companies))
print(max(companies))
print(min(companies))

#add a element
prices = {10,5,78,45,96}
prices.add(50)
print(prices)

#remove and discard
# prices = {10,25,42,45,75}
# print(prices.remove(29)) # throw an error 

prices = {52,45,75,84,95}
prices.discard(40)   # does not throw an error if element does not exist 
print(prices)

#pop
prices = {10,25,42,45,75}
prices.pop
print(prices)

#delete a set
del prices

#UNION & INTERSECTION
old_price = {10,25,40,78,90}
new_price = {10,50,25,85,70}

print(old_price.union(new_price))
print(old_price.intersection(new_price))
