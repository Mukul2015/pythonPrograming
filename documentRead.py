#It will read full document if we use 'read'
f = open("document.txt")
print(f.read())

print("####################")
#It will read 'single line' from a document if we use 'readline'
f = open("document.txt")
print(f.readline())   
f.close()

print("####################")
#It will read full document if we use this loop
f = open("document.txt")
for x in f:
    print(x)

print("####################")
#It will read 'single line' from a document if we use 'readline'
file = open("document.txt")     
for line in file.readlines():  # read all documents and store in List[]     
 print(line)
 file.close()

print("#########=========###########")
#It will read 'single line' from a document if we use 'readline'
file = open("document.txt")     
line = file.readline()     
while line != "":
  print(line)
  line = file.readline()
file.close()

print("####################")
# I will Return the 5 first characters of the file:
with open('document1.txt', 'r') as file:
  content = file.readlines()
  reversed(content)
  with open('document1.txt', 'w') as file:
    for line in reversed(content):
      file.write(line)
 