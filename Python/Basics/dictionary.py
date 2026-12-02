# dictionary = a changeable, unordered collection of unique key:value pairs
            #    fast because they use hashing, allow us to access a value quickly
            #  key : value  
capitals = {'USA': 'Washington DC', 
            'India': 'New Delhi', 
            'China': 'Beijing', 
            'Russia': 'Moscow'}

print(capitals['Russia']) # this is how you access a value in a dictionary
print(capitals.get('India')) # get() is safer than the first method because it won't throw an error if the key doesn't exist
print(capitals.keys()) # returns a list of keys
print(capitals.values()) # returns a list of values
print(capitals.items()) # returns a list of tuples
capitals.update({'Germany': 'Berlin'}) # adds a new key:value pair to the dictionary
capitals.update({'USA': 'Las Vegas'}) # updates the value of an existing key with a new value
capitals.pop('China') # removes a key:value pair from the dictionary
capitals.popitem() # removes the last key:value pair from the dictionary
del capitals['Russia'] # deletes the key:value pair from the dictionary 