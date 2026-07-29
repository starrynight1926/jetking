handle = open("mbox-short.txt")
lst = list()

for line in handle:
    if "From" in line or "from" in line:
        lst.append(line)

for line in lst:
    words = line.split()
    for word in words:
        if "@" in word and "." in word:
            print(word)

# # check line by line in the file
# for line in handle:
#     if line.startswith("From "):
#         lst.append(line)

# # check line which has email
# for line in lst:
#     words = line.split()
#     print(words)
#     print(words[1])
