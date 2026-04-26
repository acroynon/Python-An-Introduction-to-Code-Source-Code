import re;

search = "Hello World";

result = re.search("He..o", search);

span = result.span();
string = result.string;
group = result.group();

print("span: " + str(span));
print("String: " + string);
print("group: " + group);