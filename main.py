from datetime import datetime

f = open("chat.txt", "r", encoding="utf8")
chat = f.read()

# creates chat_list
chat_list = chat.split("\n")
chat_list.pop(0)
chat_list.remove("")
for i in range(len(chat_list)):
    if "/" not in chat_list[i]:
        # print(chat_list[i])
        chat_list[i-1] = chat_list[i-1] + "\n" + chat_list[i]
        chat_list.pop(i)
        i -= 1

    if i+1 >= len(chat_list):
        break


def find_name(function_list, line):
    chat_pivot = function_list[line].find("m - ")
    if chat_pivot == -1 or "pinned" in function_list[line] or "You started a call" in function_list[line]:
        return
    chat_msg_start = function_list[line][chat_pivot:].find(":") + chat_pivot
    return function_list[line][chat_pivot+4:chat_msg_start]


def find_name_jodie(function_list, line):
    chat_pivot = function_list[line].find(" PM] ")
    if chat_pivot == -1 or "pinned" in function_list[line] or "You started a call" in function_list[line]:
        return
    chat_msg_start = function_list[line][chat_pivot:].find(":") + chat_pivot
    return function_list[line][chat_pivot+5:chat_msg_start]


def msg_counter(function_list):
    name_list = []
    name_counter = []
    for f_i in range(len(function_list)):
        if function_list[0][0] == "[":
            name = find_name_jodie(function_list, f_i)
        else:
            name = find_name(function_list, f_i)
        if name is not None:
            if name not in name_list:
                # print(chat_list[f_i])
                name_list.append(name)
                name_counter.append(0)

            name_counter[name_list.index(name)] += 1

    return name_list, name_counter


def split_dates_jodie(function_list):
    dates = []
    split_dates = []

    for f_i in range(len(function_list)):
        date = function_list[f_i][function_list[f_i].find("[")+1:function_list[f_i].find("[")+11]
        if "/" not in date or date.find("/") > 4:
            continue
        if date not in dates:
            position = len(split_dates)
            dates.append(date)
            split_dates.append([])
        split_dates[position].append(str(function_list[f_i]))

    return dates, split_dates


def dates(f_chat_list):
    dates_list, split_dates_list = split_dates_jodie(f_chat_list)

    f = open("messages.txt", "w", encoding="utf-8")
    for i in range(len(split_dates_list)):
        names, names_counter = msg_counter(split_dates_list[i])
        for x in range(len(names)):
            f.write(f'"{names[x]}" sent {names_counter[x]} messages on {dates_list[i]}\n')
        f.write("\n")


def main(f_chat_list):
    names, names_counter = msg_counter(f_chat_list)
    for i in range(len(names)):
        print(f"{names[i]} has sent {names_counter[i]} messages")

def streak(f_chat_list):
    dates_list, split_dates_list = split_dates_jodie(f_chat_list)
    # print(dates_list)
    high_score = 0
    high_score_date = ""
    all_time_high_score = 0
    date_start = []

    for i in range(len(dates_list)):
        try:
            date1 = datetime(int(dates_list[i][6:]), int(dates_list[i][3:5]), int(dates_list[i][0:2]))
            date2 = datetime(int(dates_list[i+1][6:]), int(dates_list[i+1][3:5]), int(dates_list[i+1][0:2]))
        except:
            pass
        duration = date2-date1
        duration = duration.total_seconds()

        if duration <= 86400:
            high_score += 1
            high_score_date = date2
        else:
            if all_time_high_score < high_score:
                all_time_high_score = high_score
                all_time_date = high_score_date
                date_start.append(dates_list[i+1])
        if dates_list[i] == "19/06/2024":
            all_time_high_score = high_score
            all_time_date = high_score_date
            high_score = 0

    print(f"the highest messaging streak was {all_time_high_score} days,it started on {date_start}, and it ended on {all_time_date}")

# dates(chat_list)
# main(chat_list)
# streak(chat_list)
