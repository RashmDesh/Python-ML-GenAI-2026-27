data=(10,20,30,40)

print(data)
data[0]=11   # gives error beacuse tuple is immutable
data[0]=21   #  gives error
data.append(50)

print("Chaned:",data) # gives error

# compile time  red 
# reuntime error symantic error