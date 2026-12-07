#Creating Dict
stock_prices = {
    'company' : 'KPMG',
    'price' : 1230
}
print(type(stock_prices))
print(stock_prices)

#Dict Operations
#Add Key & Value
stock_prices['EDIDTA'] = 14548
stock_prices['Put Option'] = 'Buy'

#Update ELement 
stock_prices['company'] = 'Celebal'
print(stock_prices)

#Length of Dict
print(len(stock_prices))

#print the value of a key
print(stock_prices["EDIDTA"])


#1st Method 
print(stock_prices.items())

#2nd Method 
print(stock_prices.values())

#3rd Method 
print(stock_prices.keys())

list = list(stock_prices.values())
print(list)

stock_prices.clear()
print(stock_prices)

text = "A futures contract is a derivative but the futures exchange doesn't call them derivatives they call them futures"

word_count = {}

texts = text.split()

for word in texts:
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1

print(word_count)
