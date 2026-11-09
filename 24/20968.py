with open("20968.txt", 'r') as file:
    data = file.readline()
for i in ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]:
    data = data.replace(i, "-")