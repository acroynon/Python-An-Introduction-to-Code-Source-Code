import re;

search = "Hello Hello";

results = re.finditer("He..o", search);

for i in results:
    print(i);