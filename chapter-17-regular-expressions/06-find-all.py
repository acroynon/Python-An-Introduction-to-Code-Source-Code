import re;

search = "banana bread tastes really good";

result = re.findall(r"\bb\w+\b", search);

print(result);