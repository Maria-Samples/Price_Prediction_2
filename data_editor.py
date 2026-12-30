import pandas;

data_sample =  pandas.read_csv('housing_in_london_monthly_variables (copy).csv');
print(data_sample['date'][0]);

date_list = [];

for x in range(0, data_sample['date'].size):
    date_list.append(data_sample['date'][x].split('-'));



for x in range(0, len(date_list)):
    date_list[x].pop(2);



smallest_value = 2000;
for x in range(0, len(date_list)):
    if(int(date_list[x][0]) < int(smallest_value)):
        smallest_value = date_list[x][0];

for x in range(0, len(date_list)):
    date_list[x][0] = ((int(date_list[x][0]) - int(smallest_value)) * 12);


week_list = [];
for x in range(0, len(date_list)):
    week_list.append(date_list[x][0] + int(date_list[x][1]));

print(type(data_sample));
pandas.concat([pandas.DataFrame([week_list]), data_sample], axis=1).to_csv("housing_in_london_monthly_variables (copy).csv", index = False, header = False);