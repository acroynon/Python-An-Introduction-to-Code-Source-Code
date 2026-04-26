import re;

search = "This is a test \nsentence";

result = re.split("\s+", search);

print(result);