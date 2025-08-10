lst = {3,5,7}

itr = iter(lst)
 

while True:
    try:

        print(next(itr))
    except StopIteration:
        break