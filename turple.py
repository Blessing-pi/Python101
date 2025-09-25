my_tuple = ()

colors = ("red", "blue", "green")

single = ("apple")

temp =list(colors)
temp[1] = "yellow"
colors = tuple(temp)
print(colors)

