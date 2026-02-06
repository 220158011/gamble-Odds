import pandas as pd
import requests
from bs4 import BeautifulSoup
import os

url = "https://goal.hk33.com/odds2/hdc/2026-02-06"
headers = {
    "Cookie": "lang=zh-hant; user_id=11867; user_device_fingerprint=cf9b19cfc0e7493590264a01afb70331; _ga_HH8TSD7T52=GS2.1.s1770022458$o6$g0$t1770022462$j56$l0$h0; PHPSESSID=rn4553goi2jbpkbj5304t66o92; user_verifier=09885dd830ab00d1fab98293ff7f4f2c40a9d5a70468fbb4bd4d909469065d69; user_auth_token=pp1XzsYkd5FxwGf6hGmcLAspdTMrE37g; _gid=GA1.2.281815527.1770403884; _gat_gtag_UA_52997682_6=1; i_am_18_or_over=1; _ga_JF14KEMH24=GS2.1.s1770403884$o115$g1$t1770403898$j46$l0$h0; _ga=GA1.2.777001977.1762609265",
    "user-agent": "Mozilla/5.0 (Linux; Android 6.0; Nexus 5 Build/MRA58N) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Mobile Safari/537.36"
} 

response = requests.get(url, headers=headers)
with open('output.html' , 'w' , encoding='utf-8') as f:
    f.write(response.text)

# 创建一个空字典以存储不同的 DataFrame
data_dict = {}

soup = BeautifulSoup(response.text, "html.parser")
matches = soup.find_all("div", class_="match mb_s")

for match in matches:
    # 获取联赛信息
    league_div = match.find("div", class_="match_league ptb_xxs")
    if league_div:
        league = league_div.text.strip()
    else:
        continue

    # 获取比赛结果
    result_div = match.find("div", class_="match_result_score fs_xxxxl fw_900")
    if result_div:
        score = result_div.text.strip().split(':')
        home_score = int(score[0].strip())
        visitor_score = int(score[1].strip())
    else:
        continue  # 如果没有结果，跳过该比赛


    # 获取所有赔率的行
    odds_rows = match.find_all("tr", attrs={"data-match-status": "PREEVENT"})

    if len(odds_rows) >= 2:  # 确保有至少两行
        last_odds = odds_rows[-1]  # 最后一行
        second_last_odds = odds_rows[-2]  # 倒数第二行

        # 提取最后一行的信息
        odds_line_last = last_odds.find("td", class_="odds_line").text.strip()
        home_odds_last = float(last_odds.find("td", class_="odds_1").text.strip())
        visitor_odds_last = float(last_odds.find("td", class_="odds_3").text.strip())

        # 提取倒数第二行的信息
        odds_line_second_last = second_last_odds.find("td", class_="odds_line").text.strip()
        home_odds_second_last = float(second_last_odds.find("td", class_="odds_1").text.strip())
        visitor_odds_second_last = float(second_last_odds.find("td", class_="odds_3").text.strip())

        # 计算差值并转换为整数
        home_odds_diff = round((home_odds_last - home_odds_second_last) * 100)
        visitor_odds_diff = round((visitor_odds_last - visitor_odds_second_last) * 100)

        # 格式化输出
        home_odds_diff_str = f"+{home_odds_diff}" if home_odds_diff > 0 else f"{home_odds_diff}"
        visitor_odds_diff_str = f"+{visitor_odds_diff}" if visitor_odds_diff > 0 else f"{visitor_odds_diff}"

        # 生成字典键名
        key = f"{home_odds_diff_str} {visitor_odds_diff_str}"

        score_diff = home_score - visitor_score

        if odds_line_last == "0":
            if score_diff > 0:
                result = "win"
            elif score_diff == 0:
                result = "draw"
            else:
                result = "lose"
        elif odds_line_last == "0/+0.5":
            if score_diff >= 0:
                result = "win"
            else:
                result = "lose"
        elif odds_line_last == "0/-0.5":
            if score_diff >= 1:
                result = "win"
            else:
                result = "lose"
        elif odds_line_last == "+0.5/+1":
            if score_diff >= 0:
                result = "win"
            else:
                result = "lose"
        elif odds_line_last == "-0.5/-1":
            if score_diff >= 1:
                result = "win"
            else:
                result = "lose"
        elif odds_line_last == "+1":
            if score_diff >= 0:
                result = "win"
            elif score_diff == -1:
                result = "draw"
            else:
                result = "lose"
        elif odds_line_last == "-1":
            if score_diff >= 2:
                result = "win"
            elif score_diff == 1:
                result = "draw"
            else:
                result = "lose"
        elif odds_line_last == "+1/+1.5":
            if score_diff > -2:
                result = "win"
            else:
                result = "lose"
        elif odds_line_last == "-1/-1.5":
            if score_diff >= 2:
                result = "win"
            else:
                result = "lose"
        elif odds_line_last == "+1.5/+2":
            if score_diff >= -1:
                result = "win"
            else:
                result = "lose"
        elif odds_line_last == "-1.5/-2":
            if score_diff >= 2:
                result = "win"
            else:
                result = "lose"
        elif odds_line_last == "+2":
            if score_diff >= -1:
                result = "win"
            elif score_diff == -2:
                result = "draw"
            else:
                result = "lose"
        elif odds_line_last == "-2":
            if score_diff >= 3:
                result = "win"
            elif score_diff == 2:
                result = "draw"
            else:
                result = "lose"
        elif odds_line_last == "+2/+2.5":
            if score_diff > -3:
                result = "win"
            else:
                result = "lose"
        elif odds_line_last == "-2/-2.5":
            if score_diff >= 3:
                result = "win"
            else:
                result = "lose"
        elif odds_line_last == "+2.5/+3":
            if score_diff >= -2:
                result = "win"
            else:
                result = "lose"
        elif odds_line_last == "-2.5/-3":
            if score_diff >= 3:
                result = "win"
            else:
                result = "lose"
        elif odds_line_last == "+3":
            if score_diff >= -2:
                result = "win"
            elif score_diff == -3:
                result = "draw"
            else:
                result = "lose"
        elif odds_line_last == "-3":
            if score_diff >= 4:
                result = "win"
            elif score_diff == 3:
                result = "draw"
            else:
                result = "lose"
        else:
            result = "unknown"  # 如果赔率格式不符合预期

        formatted_score = f"{score[0].strip()} : {score[1].strip()}"

        # 将数据添加到字典中
        if key not in data_dict:
            data_dict[key] = []

        data_dict[key].append({
            "Odds Line": odds_line_last,
            "Home": home_odds_last,
            "Home Odds Diff": home_odds_diff_str,
            "Visitor": visitor_odds_last,
            "Visitor Odds Diff": visitor_odds_diff_str,
            "Result": result,
            "League": league,
            "Score": formatted_score,
        })

# 将每个组的数据保存到不同的 Excel 文件
for key, data_list in data_dict.items():
    df = pd.DataFrame(data_list)
    file_name = f"{key.replace(' ', ' ')}.xlsx"  # 用下划线替换空格以便于文件命名

    # 尝试读取现有数据
    if os.path.exists(file_name):
        existing_df = pd.read_excel(file_name)
        combined_df = pd.concat([existing_df, df], ignore_index=True)  # 合并数据
    else:
        combined_df = df  # 如果文件不存在，则直接使用新数据

    # 保存合并后的数据
    combined_df.to_excel(file_name, index=False)
    print(f"数据已成功保存到 {file_name}")