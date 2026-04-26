import re;

search = "This is a test \nsentence";

result = re.sub("\s+", " ", search);

print(result);