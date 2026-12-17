from numpy import loadtxt
values = loadtxt('values.txt',float)
largest =0.0
for x in values:
    if x> largest:
        largest=x
print(largest)

#to deal with negatives we can use largest = values[0] (it compares only elements present in value.txt)