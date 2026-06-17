names = ['Micheal', 'Jen','John']
print(names)

names.append('Niamh') 
print(names)
print(names[0])
print(names[3])
#print(names[4]) #No index
print(names[-2:-1])
names.pop(1)
print(names)

names.append('Conor')
names.append('Leah')
names.append('Kevin')
for name in names:
    print(name)

for i in range(len(names)):
    print(names[i])