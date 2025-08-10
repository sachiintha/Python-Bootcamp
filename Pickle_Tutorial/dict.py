import pickle

#data = {'Name':'Sachintha', 'age': 25}


with open("dict.pickle", "rb") as f:
    dict_import = pickle.load(f)


print(dict_import)

'''
filename = 'dict.pickle'
with open(filename, "wb") as f:
    pickle.dump(data, f)
    
    '''