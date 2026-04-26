from datetime import datetime;

date = datetime(1190, 5, 17, 15, 35, 12, 200);
formatted = date.strftime("%d-%m-%y");

print(formatted);