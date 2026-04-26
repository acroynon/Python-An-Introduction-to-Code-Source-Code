import re;

search = "0345212344";

result = re.fullmatch("[0-9]+", search);

print(result);