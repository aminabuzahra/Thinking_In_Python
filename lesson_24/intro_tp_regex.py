import re
text = "Hello Alwalaa 1213"


a = re.findall(r"[0-9a-zA-Z]+", text)

print(a)

# if "Walaa".lower() in text.lower():
#     print("Found !")
# else:
#     print("Not found :(")

