import calendar;

year = 2021;
month = 3;

view = calendar.month(year, month);
print(view);

calendar.setfirstweekday(calendar.SUNDAY);

view = calendar.month(year, month);
print(view);