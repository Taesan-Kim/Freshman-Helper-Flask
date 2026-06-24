import pandas as pd


def save(food, location, _star_, review):
    idx = len(pd.read_csv("food_recommand01.csv"))
    new_df = pd.DataFrame(
        {"food": food, "location": location, "_star_": _star_, "review": review},
        index=[idx],
    )
    new_df.to_csv("food_recommand01.csv", mode="a", header=False)
    return None


def load_list01():
    food_list = []
    df = pd.read_csv("food_recommand01.csv")
    for i in range(len(df)):
        food_list.append(df.iloc[i].tolist())
    return food_list


def now_index01():
    df = pd.read_csv("food_recommand01.csv")
    return len(df) - 1


def load_food01(idx):
    df = pd.read_csv("food_recommand01.csv")
    food_info = df.iloc[idx]
    return food_info


# 예소드 리뷰 참조 시작.


def yes_save(name, cost, _star_, _foodpoint_, review):
    idx = len(pd.read_csv("yes_food_recommand01.csv"))
    new_df = pd.DataFrame(
        {
            "name": name,
            "cost": cost,
            "_star_": _star_,
            "_foodpoint_": _foodpoint_,
            "review": review,
        },
        index=[idx],
    )
    new_df.to_csv("yes_food_recommand01.csv", mode="a", header=False)
    return None


def yes_load_list01():
    food_list = []
    df = pd.read_csv("yes_food_recommand01.csv")
    for i in range(len(df)):
        food_list.append(df.iloc[i].tolist())
    return food_list


def yes_now_index01():
    df = pd.read_csv("yes_food_recommand01.csv")
    return len(df) - 1


def yes_load_food01(idx):
    df = pd.read_csv("yes_food_recommand01.csv")
    food_info = df.iloc[idx]
    return food_info


# 드랍탑 리뷰 참조 시작.


def drop_save(name, cost, _star_, _foodpoint_, review):
    idx = len(pd.read_csv("drop_food_recommand01.csv"))
    new_df = pd.DataFrame(
        {
            "name": name,
            "cost": cost,
            "_star_": _star_,
            "_foodpoint_": _foodpoint_,
            "review": review,
        },
        index=[idx],
    )
    new_df.to_csv("drop_food_recommand01.csv", mode="a", header=False)
    return None


def drop_load_list01():
    food_list = []
    df = pd.read_csv("drop_food_recommand01.csv")
    for i in range(len(df)):
        food_list.append(df.iloc[i].tolist())
    return food_list


def drop_now_index01():
    df = pd.read_csv("drop_food_recommand01.csv")
    return len(df) - 1


def drop_load_food01(idx):
    df = pd.read_csv("drop_food_recommand01.csv")
    food_info = df.iloc[idx]
    return food_info


# 학관 리뷰 참조 시작.


def hak_save(name, cost, _star_, _foodpoint_, review):
    idx = len(pd.read_csv("hak_food_recommand01.csv"))
    new_df = pd.DataFrame(
        {
            "name": name,
            "cost": cost,
            "_star_": _star_,
            "_foodpoint_": _foodpoint_,
            "review": review,
        },
        index=[idx],
    )
    new_df.to_csv("hak_food_recommand01.csv", mode="a", header=False)
    return None


def hak_load_list01():
    food_list = []
    df = pd.read_csv("hak_food_recommand01.csv")
    for i in range(len(df)):
        food_list.append(df.iloc[i].tolist())
    return food_list


def hak_now_index01():
    df = pd.read_csv("hak_food_recommand01.csv")
    return len(df) - 1


def hak_load_food01(idx):
    df = pd.read_csv("hak_food_recommand01.csv")
    food_info = df.iloc[idx]
    return food_info


# 라운지 리뷰 참조 시작.


def rog_save(name, cost, _star_, _foodpoint_, review):
    idx = len(pd.read_csv("rog_food_recommand01.csv"))
    new_df = pd.DataFrame(
        {
            "name": name,
            "cost": cost,
            "_star_": _star_,
            "_foodpoint_": _foodpoint_,
            "review": review,
        },
        index=[idx],
    )
    new_df.to_csv("rog_food_recommand01.csv", mode="a", header=False)
    return None


def rog_load_list01():
    food_list = []
    df = pd.read_csv("rog_food_recommand01.csv")
    for i in range(len(df)):
        food_list.append(df.iloc[i].tolist())
    return food_list


def rog_now_index01():
    df = pd.read_csv("rog_food_recommand01.csv")
    return len(df) - 1


def rog_load_food01(idx):
    df = pd.read_csv("rog_food_recommand01.csv")
    food_info = df.iloc[idx]
    return food_info


# 맘스 리뷰 참조 시작.


def moms_save(name, cost, _star_, _foodpoint_, review):
    idx = len(pd.read_csv("moms_food_recommand01.csv"))
    new_df = pd.DataFrame(
        {
            "name": name,
            "cost": cost,
            "_star_": _star_,
            "_foodpoint_": _foodpoint_,
            "review": review,
        },
        index=[idx],
    )
    new_df.to_csv("moms_food_recommand01.csv", mode="a", header=False)
    return None


def moms_load_list01():
    food_list = []
    df = pd.read_csv("moms_food_recommand01.csv")
    for i in range(len(df)):
        food_list.append(df.iloc[i].tolist())
    return food_list


def moms_now_index01():
    df = pd.read_csv("moms_food_recommand01.csv")
    return len(df) - 1


def moms_load_food01(idx):
    df = pd.read_csv("moms_food_recommand01.csv")
    food_info = df.iloc[idx]
    return food_info


# 명성 리뷰 참조 시작.


def msong_save(name, cost, _star_, _foodpoint_, review):
    idx = len(pd.read_csv("msong_food_recommand01.csv"))
    new_df = pd.DataFrame(
        {
            "name": name,
            "cost": cost,
            "_star_": _star_,
            "_foodpoint_": _foodpoint_,
            "review": review,
        },
        index=[idx],
    )
    new_df.to_csv("msong_food_recommand01.csv", mode="a", header=False)
    return None


def msong_load_list01():
    food_list = []
    df = pd.read_csv("msong_food_recommand01.csv")
    for i in range(len(df)):
        food_list.append(df.iloc[i].tolist())
    return food_list


def msong_now_index01():
    df = pd.read_csv("msong_food_recommand01.csv")
    return len(df) - 1


def msong_load_food01(idx):
    df = pd.read_csv("msong_food_recommand01.csv")
    food_info = df.iloc[idx]
    return food_info


#
#
#
#
#
#
#
#
# 동아리 프로그램 시작.


def club_save(name, cost, _star_, stage, review):
    idx = len(pd.read_csv("club_recommand01.csv"))
    new_df = pd.DataFrame(
        {
            "name": name,
            "cost": cost,
            "_star_": _star_,
            "stage": stage,
            "review": review,
        },
        index=[idx],
    )
    new_df.to_csv("club_recommand01.csv", mode="a", header=False)
    return None


def club_load_list01():
    club_list = []
    df = pd.read_csv("club_recommand01.csv")
    for i in range(len(df)):
        club_list.append(df.iloc[i].tolist())
    return club_list


def club_now_index01():
    df = pd.read_csv("club_recommand01.csv")
    return len(df) - 1


def club_load_club01(idx):
    df = pd.read_csv("club_recommand01.csv")
    club_info = df.iloc[idx]
    return club_info


if __name__ == "__main__":
    load_list()
