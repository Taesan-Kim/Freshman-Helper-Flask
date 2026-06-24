"""----------------------------------------------------------------
Author           : Tae-san Kim & Eui-jin Kim
Created          : 14-10-2023
Modified         : 24-06-2026
Language/ver     : Python 3.11 / Flask

Description      : 
Main application entry point for the HGU Campus Compass web service.
This module initializes the Flask web server and handles core routing 
for the freshman helper platform. 

Key Integrations & Features:
- Personality-based academic society and club recommendation engine. (Developed by Eui-jin Kim)
- Interactive review aggregation board for campus cafeterias and clubs. (Developed by Tae-san Kim)
- Official university media and announcement dashboard integration. (Developed by Tae-san Kim)
----------------------------------------------------------------"""

from flask import Flask, render_template, request, redirect, url_for
import sys

application01 = Flask(__name__)
import food_recommand


@application01.route("/")
def main01():
    return render_template("main01.html")


@application01.route("/main02")
def main02():
    return render_template("main02.html")


@application01.route("/menu")
def menu():
    return render_template("menu.html")


@application01.route("/welcome")
def welcome():
    return render_template("welcome.html")


@application01.route("/food01")
def food01():
    return render_template("/review_food01/food01.html")


@application01.route("/club01")
def club01():
    return render_template("/club_main/club_main.html")


@application01.route("/club_main02")
def club_main02():
    return render_template("/club_main/club_main02.html")


# 동아리 찾기 시작


@application01.route("/club_find")
def club_find():
    return render_template("/club_find/club_find_main.html")


@application01.route("/club_q01")
def club_q01():
    return render_template("/club_find/club_q01.html")


@application01.route("/club_result")
def club_result():
    # 변수 8개

    Activeness = 0
    Static = 0

    Group = 0
    Personal = 0

    Frequently = 0
    Occasionally = 0

    You = 0
    Me = 0

    # 동아리 유형

    C_Perform = {
        "꾼들": [12, 3, 12, 3, 12, 3, 3, 12],
        "두나미스": [8, 7, 13, 2, 7, 8, 11, 4],
        "레버리": [5, 10, 6, 9, 13, 2, 2, 13],
        "리퀴드": [9, 6, 8, 7, 10, 5, 11, 4],
        "소울": [6, 9, 5, 10, 11, 4, 10, 5],
        "어메이징_스토리": [12, 3, 12, 3, 12, 3, 11, 4],
        "즉흥적_새벽_두시": [10, 5, 5, 10, 9, 6, 2, 13],
        "피치파이프": [6, 9, 14, 1, 9, 6, 2, 13],
        "하향": [10, 5, 9, 6, 10, 5, 12, 3],
        "한동대학교_응원단": [14, 1, 13, 2, 12, 3, 8, 7],
        "한동_오케스트라": [5, 10, 11, 4, 9, 6, 3, 12],
        "한풍": [13, 2, 12, 3, 9, 6, 10, 5],
        "할루시네이션": [7, 8, 3, 12, 5, 10, 1, 14],
        "Ammission": [10, 5, 4, 11, 9, 6, 0, 15],
        "GO": [10, 5, 10, 5, 10, 5, 13, 2],
        "MIC": [13, 2, 13, 2, 13, 2, 12, 3],
        "NEO": [5, 10, 5, 10, 5, 10, 2, 13],
        "Zizzy": [15, 0, 13, 2, 14, 1, 2, 13],
    }

    C_Exhibition = {
        "CANVAS": [4, 11, 4, 11, 10, 5, 2, 13],
        "HAC": [0, 15, 1, 14, 3, 12, 0, 15],
        "VAM": [8, 7, 2, 13, 3, 12, 6, 9],
    }

    C_Sport = {
        "그랜드슬램": [10, 5, 5, 10, 5, 10, 0, 15],
        "암스트롱": [13, 2, 10, 5, 13, 2, 0, 15],
        "얼리버드": [9, 6, 4, 11, 12, 3, 0, 15],
        "천풍해세": [13, 2, 5, 10, 13, 2, 5, 10],
        "한검": [9, 6, 3, 12, 3, 12, 0, 15],
        "한방_스윙스": [13, 2, 13, 2, 9, 6, 0, 15],
        "H-Milan": [12, 3, 13, 2, 9, 6, 0, 15],
        "Holy_Rams": [14, 1, 13, 2, 14, 1, 0, 15],
        "Hoops": [12, 3, 12, 3, 10, 5, 0, 15],
    }

    C_Scholarship = {
        "펜통": [0, 15, 2, 13, 3, 12, 2, 13],
        "DUDUS": [0, 15, 2, 13, 4, 11, 10, 5],
    }

    C_Volunteer = {
        "청소년_자유학교": [9, 6, 12, 3, 9, 615, 0],
        "팔레트": [8, 7, 2, 13, 5, 10, 15, 0],
        "피스메이커": [5, 10, 4, 11, 4, 11, 15, 0],
    }

    Club = [C_Perform, C_Exhibition, C_Sport, C_Scholarship, C_Volunteer]
    total_c = {
        # 공연(18)
        "꾼들": [
            [12, 3, 12, 3, 12, 3, 3, 12],
            "1995년 개교와 함께 시작된 연극동아리 꾼들입니다. 첫번째 공연, 막을 내리던 그 뿌듯함을 잊을 수 없습니다. 이토록 한가지에 열과 성을 다해본 적이 있을까? 대본 선택부터 연극 올리기까지 함께하며 끈끈해지는 우정, 도전과 성취로 내가 가진 힘을 믿게 되었습니다. 지금 이 순간, 새로운 도전을 향한 용기와 설렘을 가지고 계신가요? 나라는 틀을 깨고나와 하나의 캐릭터를 생생히 표현하는 연출팀, 의상 컨셉뿐 아니라 무대의 구조, 색, 조명, 음향까지 구상하고, 만드는 무대팀, 포스터, 티켓 디자인부터 영화 뺨치는 고퀄리티 홍보영상을 뽑아내는 기획팀까지. 연극의 ‘ㅇ’자도 몰라도 괜찮습니다. 스릴러, 로맨스, 코미디 장르를 넘나드는 대본! 소설 원작을 각색하는 등 하나하나 다듬어 ‘꾼들’의 이야기를 만들어 나가고 싶으신 분들, 언론정보 전공을 선택할 예정이거나, 대학생활의 로망을 현실로 만들고 싶은 분들에게 꾼들은 항상 열려있습니다.",
        ],
        "두나미스": [
            [8, 7, 13, 2, 7, 8, 11, 4],
            "두나미스는 1995년도부터 시작된 역사 깊은 동아리며, 남성중창만의 웅장하고 역동적인 찬양으로 하나님을 예배하는 동아리입니다. 중창뿐만 아니라 아카펠라, 흑인영가, ccm 등 다양한 장르를 넘나들고 있습니다. 축제에서 동아리 공연과 1년에 한번 ‘두나미스 콘서트’를 하며 두나미스만의 역동성과 창의성으로 감동과 은혜뿐 아니라 재미까지 있는 공연을 보여드립니다.                                     매주 2번의 정모를 통해 함께 연습하고 찬양하며 교제를 나눕니다. 2년의 실무 기간이 필수입니다. 두나미스에 들어와서 평생 함께 할 수 있는 멋지고 소중한 친구들과 찬양할 수 있다는 것은 정말 감사한 일인 것 같습니다. 두나미스의 찬양을 끊임없이 사랑해주시고 관심 가져 주시길 바랍니다. 매년 반주로 두나미스를 섬겨주시는 두나미스의 보석 ‘반주녀’님들께 감사의 말씀을 드립니다.",
        ],
        "레버리": [
            [5, 10, 6, 9, 13, 2, 2, 13],
            "레버리(Reverie)는 1998년부터 지금까지 정식 동아리로 활동하고 있는 클래식 기타동아리입니다. 매년 1학기에는 라이브 카페, 2학기에는 동아리 자체 공연을 주최하고, 방학에는 합숙을 통해, 다음학기와 내년을 준비하는 시간을 가지고 있습니다. 일주일에 3번 정모를 통해 교제를 나누고 기타연습을 하고 있으며, 필수학기는 2년입니다.                                        저희 동아리는 기타 실력을 크게 보지 않습니다. 기타에 대한 열정을 가진 사람들과 기타를 처음 접하는 사람들이 모여 함께 기타를 치고 연주하며, 친목을 나눕니다. 열정이 있다면 누구에게나 열려있는 레버리(Reverie) 입니다!!",
        ],
        "리퀴드": [
            [9, 6, 8, 7, 10, 5, 11, 4],
            "리퀴드는 1995년도부터 활동하였으며 길거리 공연, 자체 공연, 학교 축제 등의 행사를 통해 한동인들과 함께 음악을 나누고 있으며, MNT(Mission aNd Talent)라는 단체에 소속되어 매년 겨울방학에 태국으로 단기 선교를 떠나 음악을 통해 하나님 나라의 확장에 힘쓰는 동아리 입니다.                                       일주일에 한 번의 정기모임과 기도모임 등이 있으며, MNT라는 단체에 소속되어있어 매년 겨울방학에 태국으로 단기 선교를 떠납니다. 1년간의 훈련기수 기간을 거쳐 활동기수가 되며, 2년간의 활동기간이 필수입니다. 리퀴드는 단순히 음악만을 하는 동아리가 아니라 서로의 신앙과 삶을 나누는 하나의 공동체입니다. 또한, 하나님께서 주신 음악에 대한 달란트를 통해 하나님께 영광 돌리며 기쁨을 나누고 있습니다.",
        ],
        "소울": [
            [6, 9, 5, 10, 11, 4, 10, 5],
            "예수님의 수어동아리 소울은 ‘소리 없이 울리는’, ‘Sign Of Unlimited Love’의 뜻을 가진 이름으로 활동하는 한동대 유일의 수어 동아리 입니다. 소울은 1998년 농아인을 향한 하나님의 마음을 닮고자 하는 한동의 선배들이 포항제일교회 농아부에 출석하면서 시작하였습니다.                                       현재는 수어를 사용하여 농아인분들에게 한글을 알려드리고, 농아인 자녀들에게 학업적 멘토가 되어 학업에 부족함이 없도록 도와줍니다. 또한 지역아동센터에서의 수어 교육으로 아이들이 수어와 농아인에 대한 관심을 가지고, 보다 넓은 세상을 볼 수 있도록 가치를 전해줍니다. 뿐만 아니라 학교 내외적으로 수화공연, 수화제 활동을 통해 청인들에게 농인에 대해 알리며 농아인과 건청인을 잇는 다리 역할을 하기 위해 기도하고 노력하고 있습니다.                                        하나님께서는 농아인에게 눈으로 듣고 손으로 말하는 달란트를 주셨고, 건청인에게는 귀로 듣고 입으로 말하는 달란트를 주셨습니다. 서로 다를 뿐, 어느 것도 잘못된 달란트가 아닙니다. 소울은 서로의 달란트를 나누며 하나님의 사랑을 전하는 동아리입니다. 손짓 몸짓을 통해 하나님을 전하는 기쁨, 차별 없이 소외된 이들을 돌보시는 예수님의 동일한 사랑. 소울을 통해 느꼈던 감동을 여러분들과 함께 나누고 싶습니다.",
        ],
        "어메이징_스토리": [
            [12, 3, 12, 3, 12, 3, 11, 4],
            "1997년 9월, '연극으로 예배드리기를' 소망하며 Amazing Story라는 동아리가 세워졌습니다. 한동을 향해 하나님이 말씀하시고자 하는 그 놀라운 이야기들을 전하고 싶었습니다. 연극 내용을 통해서 하나님에게 직접 예배들이는 것도 좋지만, 연극을 준비하는 모든 과정 가운데 하나님의 은혜를 더하고, 기도로 공연으로 나아가는 Amazing Story, 그것이 어스가 바라는 연극입니다. 1998년 제 1회 정기공연 <Unforgiven>을 시작으로, 한 학기에 한 번의 공연을 꾸준히 올리고 있습니다. 현재는 Mission and Talent 단체에 속해 매 해 겨울 태국으로 \“effect of love\”와 \“내마음의 버스\”라는 무언극을 준비하여 하나님의 사랑을 전하러 단기선교를 다녀오고 있습니다.                                     여러분, 무대에 서서 마음껏 끼를 펼칠, 연극의 메시지를 두고 기도하며 준비할 여러분을 기다립니다. 어스 모두의 재능과 열정을 사랑으로 묶으면 연극 드림이 기쁨이 되는 동아리 Amazing Story입니다.",
        ],
        "즉흥적_새벽_두시": [
            [10, 5, 5, 10, 9, 6, 2, 13],
            "Jazzy 하고 funky 한 음악에 퐁-당 빠지고 싶은 분들, 다양한 장르를 색다르게 커버해보고 싶은 분들, 자유롭게 소통하며 우리의 음악을 만들어 가고 싶은 분들,                                     즉새두는?                   즉흥적 새벽 두시의 약자로, 2015년부터 정식으로 동아리 활동을 시작한 한동대학교 유일무이 재즈&어쿠스틱 밴드입니다.                                       즉새두는?                   매 학기 길거리 공연과 자체 공연을 계획하고 있고, 그 외 한스트 공연이나 축제 공연 등 전반적인 공연 활동에 참여해 관객과 소통하기 위해 항상 노력하고 있습니다. 또한 다양한 SNS를 적극적으로 활용하여 재즈뿐만 아니라 가요, POP 등 다양한 장르를 커버하고 있습니다!                                        즉새두는?                   자유와 소통, 재밍(Jamming)과 정기 공연을 중요한 가치로 여기고 있습니다. 더불어 '즉새두'라는 이름 아래 모두가 하나 되어 음악을 즐기고 실력을 갈고닦는 것에 중점을 두어 활동하고 있습니다!                                        즉새두는?                   지난 시간 동안 음악과 활동에 집중하여 한동대학교의 다양한 공연을 주도해왔고, 지금도 많은 타 동아리들과 협력하고 동역하며 한동대학교의 음악적 문화에 많은 영향을 끼치고 있습니다.                    자신의 색깔과 끼를 표현하고 싶은 분들, 음악을 진정 즐길 줄 아는 분들, 열정을 가지고 열심히 활동할 수 있는 분들이라면 누구나 즉새두로 오세요!!",
        ],
        "피치파이프": [
            [6, 9, 14, 1, 9, 6, 2, 13],
            "피치파이프란 아카펠라를 시작할 때 첫 음을 맞춰주는 절대 음을 내는 악기입니다. 저희 공동체의 구성원들이 절대 음에 맞춰 노래를 하듯이 저희의 삶도 하나님의 절대 기준을 따라 살아가자는 의미를 가지고 있습니다.                                       피치파이프는 한동대학교의 개교 시기인 1995년부터 지금까지 학교의 공식적인 행사 참여는 물론, 각 지역의 여러 교회에서 아카펠라로 찬양하는 활동들을 이어오고 있습니다. 일주일에 2번 정기모임을 가지고 있으며, 매시간 예배로 시작하여 아카펠라 연습을 하는 순서로 진행하고 있습니다.                                        아카펠라라는 방식으로 서로 다른 목소리가 하나의 아름다운 하모니를 내며 모든 구성원들이 연합하여 하나된 교회로 세워져 가는 것이 저희가 아카펠라를 통해 이루고자 하는 비전입니다. 또 구성원들 간에 소통과 사랑을 중요하게 여기는 공동체이기 때문에 피치파이프 활동을 통해 하나님 안에서 하나된 공동체가 무엇인지 배울 수 있습니다.                                        피치파이프는 하나님을 찬양하는 아카펠라 동아리입니다. 아카펠라를 통해 하나님을 찬양하길 기뻐하고 공동체 구성원들과 함께 행복한 추억을 만들어가길 원하는 분들은 피치파이프로 오세요~!",
        ],
        "하향": [
            [10, 5, 9, 6, 10, 5, 12, 3],
            "하향은 한국 무용을 통해 하나님을 예배하고 찬양하는 동아리입니다. 하향은 하늘을 향한 춤의 줄임말로 기독교, 선교, 공연의 세 가지 가치를 가지고 한국 무용을 연습하며 하나님을 예배합니다. 잠언 31장 30절 \‘고운 것도 거짓되고 아름다운 것도 헛되나 오직 여호와를 경외하는 여자는 칭찬을 받을 것이라\’ 을 주제 말씀으로 삼고 있습니다.                                     하향은 매주 말씀 나눔 시간과 연습 전 기도를 통해 기독교 동아리의 가치를, 매년 3주간의 태국 선교를 통해 선교 동아리의 가치를 추구합니다. 특히 MNT라는 문화선교단체에 소속되어 태국에서 하나님의 이름을 전하는 일에 동참하고 있습니다. 또한 많은 연습과 다양한 교내 외 사역을 통해 공연 동아리의 가치를 지키며 활동하고 있습니다. 더불어 사랑의 공동체를 지향하며 하나님을 섬기는 동역자로 함께 기쁨과 슬픔을 나누며 믿음으로 성장하는 것에 의의를 두고 있습니다.",
        ],
        "한동대학교_응원단": [
            [14, 1, 13, 2, 12, 3, 8, 7],
            "안녕하세요! 저희는 한동대학교와 포항시를 넘어 대한민국을 응원하는 한동대학교 응원단 입니다. 저희 한동대학교 응원단은 ‘액션 치어리딩’으로 매년 사랑의마라톤, 한동컵 등 학교 주요 행사의 공연을 섬기며 다양한 자리에서 한동인들을 응원하고 있습니다. 또한, 포항 지역에 대한 지속적인 관심을 가지고 포항지역사회를 함께 응원하고 있습니다. \‘그대에게\’ , \‘리턴즈\’와 같은 곡으로 무대를 구성하여 웅장하고 활기찬 무대를 연출합니다. ‘나는 언제나 그대 곁에 있겠어요’ 등과 같은 가사를 통해 지치고 힘든 순간이 찾아올지라도 항상 한동인들의 마음 속에 함께하겠다는 뜻을 담고 있습니다.                                       한동대학교 응원단은 외모가 출중하고 실력이 선천적으로 뛰어나야 하지 않습니다. 저희는 오직 \‘개인의 열정과 노력\’만을 고려하여 응원 단원을 구성하고 있습니다. 이러한 개인이 모여 사랑과 섬김의 자세로 서로 협력하며 무대를 만들어가고 있으며, 궁극적으로 \‘한동대학교 응원단\’이라는 하나의 공동체를 완성하고자 하는 동아리입니다. 하나의 공연을 선보이는 것을 뛰어넘어, 당신의 삶을 응원하는 누군가가 존재한다는 것을 전달하고자 합니다. 한동대학교 응원단과 함께 한동인들을 응원하고 힘을 얻으셨으면 좋겠습니다.",
        ],
        "한동_오케스트라": [
            [5, 10, 11, 4, 9, 6, 3, 12],
            "Handong God's Philharmonic Orchestra는 관악동아리 Winds 와 현악동아리 Soloists가 합쳐 학생지원팀과 협력하여 2012년부터 정식 활동을 시작한 교내 유일한 교향악단입니다. 매 학기 자체적으로 공연과 버스킹을, 2학기 말에는 정기공연을 진행합니다. 클래식뿐만 아니라 OST, 팝 등 다양한 장르를 악기로 함께 연주하며 아름다운 하모니를 만들어 갑니다. 한동 오케스트라에서는 서로 다른 악기와 개성을 가진 사람들이 모여 하나님 안에서 음악과 사랑으로 교제하고, 화합하여 곡을 완성해 나가는 성취감과 조화로움을 경험할 수 있습니다. 열정을 가지고 열심히 활동할 수 있는 사람이라면 누구나 환영합니다.",
        ],
        "한풍": [
            [13, 2, 12, 3, 9, 6, 10, 5],
            "안녕하세요! 사물놀이를 통해 하나님을 찬양하는 동아리, 하나님의 군악대 \‘한풍\’입니다. 저희는 \‘비파와 수금으로 여호와를 찬양할지어다(시편 150편 3절)\’ 주제 말씀을 항상 생각하며 우리의 소리와 우리의 악기로 하나님을 찬양하는 동아리입니다.                                       한풍의 대표 컨텐츠인 웃다리는 \‘요한복음 3장 16절\’의 말씀으로 구성된 사설을 통해, 하나님의 영광과 존귀를 찬양하는 군악대로서 복음을 전하고자 합니다. 웃다리 외에도 열두발, 버나, 북춤, 장구놀이, 판굿 등 다양한 컨텐츠들과 함께 매년 정기 공연을 여는 공연 동아리입니다. 또한, MNT 소속 단체로서 겨울방학에는 1년동안 연습했던 컨텐츠들을 가지고 태국으로 사역을 나갑니다. 한국 전통 악기도로 주님을 찬양할 수 있다는 것이 얼마나 즐겁고 복된 일인지 저희뿐만 아니라 공연을 보는 모든 사람이 알고 함께 즐기길 원하는 마음으로 준비합니다. 한풍에 대해 더 자세히 알고 싶다면 유튜브에 ‘한풍’이라고 검색해서 다양한 공연 영상을 참고해주세요~",
        ],
        "할루시네이션": [
            [7, 8, 3, 12, 5, 10, 1, 14],
            "\‘환영\’이라는 뜻의 할루시네이션(Hallucination)은 한동대학교 마술 동아리입니다. 2009년 마술 동호회로 시작해서 2011년에 정식 동아리로 승격하여 현재까지 이어지고 있습니다. 현재 일주일에 2번 정모를 하며, 매 학기 혹은 1년에 한 번씩 자체공연을 합니다. 그 외에도 길거리 공연이나 각 RC의 문화의 밤과 같은 행사들이 있을 때 참여하여 공연을 하기도 합니다. 마술이라는 것이 다소 생소하게 느껴질 수도 있는 활동이지만 함께 마술을 배워가고 공연을 준비하다 보면 어느새 헤어나올 수 없을 정도로 할루시네이션의 매력에 푹 빠진 자신을 발견하게 될 거예요! 마술의 매력을, 함께하는 즐거움을 느껴보고 싶은 모두를 할루시네이션으로 초대합니다~",
        ],
        "Ammission": [[10, 5, 4, 11, 9, 6, 0, 15], "한동. 어미션. 힙합. 끝."],
        "GO": [
            [10, 5, 10, 5, 10, 5, 13, 2],
            "예배하고 선교하는 워십댄스 동아리로서 선교, 예배, 워십댄스 라는 세 가지 정체성을 가지고 있는 특별한 공동체입니다.                                      G.O.는 4학기가 의무이며 학기 중에는 월, 목 저녁 7시-9시에 정모를 하고, 예배, 강의듣기, 워십댄스 티칭이 이루어집니다. 이렇게 선교를 준비하여, 여름방학과 겨울방학에 국내 및 해외로 선교를 하러 갑니다. 또한 G.O.는 많은 사람을 만나 서로 성장해나가는 훈련 공동체입니다. G.O.는 \‘가족\’이라는 특별한 제도가 있습니다. G.O. 가족은 동역자를 만나고, 우리의 하나 됨을 훈련해주는 제도입니다. 우리의 주인 되신 하나님을 춤으로써 높이고, 예배와 선교사역의 효과적인 도구로 사용할 줄 안다는 것은 진정으로 아름다운 일입니다.                                   워십을 도구로 하는 선교를 향한 마음만 있다면 누구나 지오와 함께할 수 있습니다. 하나님께 진정으로 예배를 드릴 여러분들을 환영합니다!",
        ],
        "MIC": [
            [13, 2, 13, 2, 13, 2, 12, 3],
            "MIC는 Motion In Christ의 약자로 한동대 학생들로 구성된 춤을 통해 하나님께 영광 돌리는 청소년 사역단체입니다. 주로 힙합댄스를 기반으로 활동하며 힙합뿐만 아니라 왁킹, 걸스힙합, 락킹, 하우스, 크럼프, 댄스홀, 얼반 등 다양한 장르를 접할 수 있는 기회가 있습니다.                                       MIC는 1996년에 창단되어 현재까지 이어져 오고 있으며, 학기 중 축제 및 스트릿 공연을 진행하고 컨텐츠를 자체 제작하여 서울, 경기, 강원, 경북, 대구, 부산 등 전국적으로 사역하고 있습니다. 또한 MIC는 MNT(mission and talent) 소속단체로서 겨울방학에는 태국으로 문화사역을 이어나갑니다.                                   MIC는 필수 4학기제로 운영되며, 매주 정기 모임을 가져 예배와 연습을 진행하고 다양한 공동체활동을 진행합니다.                                     혹시 다양한 장르의 춤을 통해 사역하는 것이 궁금하신 분들이 계신가요? 춤을 한번도 춰보지 않았어도 끈기와 열정을 가지고 사역에 동참해 주실 동역자를 찾습니다. 주님안에 하나가 되어 저희의 가장 아름다울 청춘의 시간을 매우 값지게 보낼 수 있기를 원합니다!",
        ],
        "NEO": [
            [5, 10, 5, 10, 5, 10, 2, 13],
            "안녕하세요? 한동대학교 유일 작사작곡 동아리 NEO입니다. NEO는 1년에 한번 작사작곡 발표회를 통해, 축제공연을 통해, 학기마다 NEO 카페를 통해 동아리원들의 음악을 선보입니다. 그러나 NEO의 작사작곡은 공연을 위해 특별한 때에만 이루어지는 것이 아닙니다. 일상 중 눈앞의 소재에 번뜩이는 멜로디, 차오르는 마음은 당신의 순간들을 음악으로 만들어줍니다.                                        매주 월요일 7시 정기모임, 도란도란 모여 회의부터 시작해서 서로의 일상과 요즘 쓰는 곡들을 나눕니다. 작사도 작곡도 안 되는 것 같을 때, 동기나 선배의 멜로디 한 구절에 기억하지 못했던 추억들이 떠오르기도 한답니다. 학기를 거듭할수록 다루는 악기와 가진 음색, 음악색깔이 모두 다른 NEO는 서로에게 좋은 음악친구가 되어갑니다. 꼭 정기모임 때가 아니어도 기타 한 대, 젖지 않은 바닥만 있다면 파티원을 구하는 것은 어려운 일도 아니랍니다.남들이 다 부르는 곡을 따라 부르는 게 지겹지는 않으신가요? 사랑하는 사람에게 세레나데를 선물하고 싶지는 않나요? 혹, 그리운 사람과의 추억만 떠올리면 생각나는 문구라도? NEO에서 대학 캠퍼스를 누리는 20대의 생기 넘치는 당신을 음악으로 남겨보세요.",
        ],
        "Zizzy": [
            [15, 0, 13, 2, 14, 1, 2, 13],
            "Zizzy의 이름처럼, 축제나 공연이 있을 때마다 화려하게 등장, 한동인들의 눈을 즐겁게 해주는 사람들이 있는 곳. 춤에 관심이 있거나 춤을 배우고 싶다면, 또는 무대에서의 환호를 즐기고 싶은 한동인이라면 이미 당신은 Zizzier! Zizzy는 한동대학교가 처음 세워진 1995년부터 현재까지 이어져 오고 있는 한동대학교 대표 춤 동아리입니다. 의무 활동기간은 2년으로, 매 학기 스트릿 공연과 학교 축제 공연, 그리고 Zizzy 자체 공연 등 다양한 무대공연을 합니다.                                       케이팝, 얼반, 힙합 등 다양한 장르의 춤을 경험하시고 싶으신 분들! 춤을 잘 추지 못하더라도 춤에 대한 열정이 있으시다면 모두 환영합니다!",
        ],
        # 전시(3)
        "CANVAS": [
            [4, 11, 4, 11, 10, 5, 2, 13],
            "1995년 개교직후 만들어져서 긴 전통을 이어오고 있으며 미술을 좋아하고 그림에 열정이 넘치는 사람들이 함께 모인 동아리입니다. 매주 정모 때마다 새로운 아이디어를 공유하며 작품활동을 하고 있고 정기적으로 전시회를 주최하여 한동인들에게 보는 즐거움과 생각할 수 있는 즐거움을 제공합니다. 또한 축제 기간에도 미술과 관련된 행사를 진행하기도 하며 캔버스원들이 다양한 경험을 자신만의 방법으로 표현할 수 있도록 전폭 지원하고 있습니다. 활동은 3학기 필수입니다.                                     미술동아리라고, 전시회를 한다고 해서 그림을 잘 그려야 한다는 편견을 버리세요, 누구나 처음은 똑같습니다. 누구나 말하고자 하는 것, 손으로 표현하고자 하는 것이 있습니다. 캔버스에 오셔서 여러분의 생각을 종이 위에, 다양한 재료들을 통해 표현해 보세요. 우리의 예술혼을 불태웁시다!",
        ],
        "HAC": [
            [0, 15, 1, 14, 3, 12, 0, 15],
            '한동대의 핵폭탄 같은 존재, 한동대학교의 유일한 서브 컬쳐, 마이너 컬쳐 동아리. 조금 더 대놓고 말해서 오타쿠 동아리.                                     HAC이 어떤 동아리인지 아직도 감이 안 오십니까? 동아리 방들을 지나다 보면 어떤 \“만화방\”을 보셨을 겁니다. 사면의 책장을 빼곡히 채운 만화책과 보드게임과 피규어들. 사람들이 항상 웃고 즐기고 있는 신비한 공간. 불이 꺼지지 않는 한동의 등대. 그곳이 바로 HAC(Handong Animation Club)입니다.                                      HAC은 한동대학교 초창기 1995년부터 함께한 역사 깊은 동아리입니다. 동아리 방에서 아직도 심심찮게 고대의 유물이 발굴되기도 하는 아주 재미있는 곳입니다. HAC의 활동을 요약하자면 "교류의 장\”이라고 할 수 있습니다. 단순히 대중적으로 잘 알려진 애니메이션이나 만화 뿐 아니라, 서로의 다양한 취향과 취미활동을 존중하고 공유하는 교류의 장. HAC만이 할 수 있는 특이한 주제의 전시회로 저희의 비주류적인 문화를 표현하는 교류의 장.                                     사람들은 매년 HAC을 \“아직도 사라지지 않은 동아리\”라고 우스갯소리를 하지만, 어찌 보면 한동대에서 사라져서는 안 되는 동아리 중 하나입니다. HAC은 저희들에게 있어, 힘든 학업과 어려운 학교 생활 속에서 쌓인 스트레스를 풀 수 있는 작은 오아시스입니다. 이곳은 저희 뿐 아니라 여러분에게도 오아시스가 될 수 있습니다. 다소 낯설 수 있는 이 문화를 다르다 배척하지 말고 그저 열린 마음으로 바라봐주세요. 그리고 당신의 세계 또한 공유해주세요. 그럼으로써 우리는 함께 즐거운 시간을 보낼 수 있을 것이고 추억이 시작 될 것입니다.',
        ],
        "VAM": [
            [8, 7, 2, 13, 3, 12, 6, 9],
            "V.A.M(Visual Art Maniacs)은 한동 유일의 사진동아리로 1995년부터 활동을 시작하였습니다. 주 1회 정모시간에 사진 스터디 및 정보 공유의 시간을 가집니다. 그 외에도 함께 출사도 나가고, 포항의 복지기관에 찾아가 사진을 찍어드리는 사회봉사활동을 통해 포항주민들을 섬기며 사진을 통해 사랑을 전하고 있습니다.                                      매 학기 배머들이 직접 정기 전시회를 열어 사진을 통한 생각을 공유하고, 스튜디오를 여는 등 학우들의 문화생활에 대한 갈증을 해소해드리고자 노력하고 있습니다.                                      저희 동아리는 사진과 관련된 활동을 정기적으로 함께하기에, 동아리원들과의 관계가 정말 친밀합니다. 그렇기에 어렵게만 생각되는 사진을 재미있고, 즐겁게 배우고 찍으실 수 있을 것입니다.",
        ],
        # 운동(9)
        "그랜드슬램": [
            [10, 5, 5, 10, 5, 10, 0, 15],
            "한동대학교 테니스 동아리 그랜드슬램은 테니스를 치고 싶은 한동인들이 언제든 자유롭게 치는 것을 목표로 하여 2004년도에 정식동아리로 인정되어 현재까지 활동을 이어나가고 있습니다.                                        매주 수요일 저녁에 동아리 정모시간을 가져 테니스 실력을 키우고 동아리원들끼리 친해지는 시간을 가집니다. 또 테니스 초보자들을 위해 동아리 내의 훈련부장들이 추가적인 훈련도 진행합니다.                                      이외에도 포항공대와 교류전, 졸업생과 재학생들 간의 교류전, 대학 테니스 대회 참가 등 다양한 활동을 하고 있으며 한동대학교 동문이신 서덕수 교수님의 지도 아래에 있습니다.                                     테니스 실력과 관계없이 꾸준히 연습하고 열정 있게 테니스를 치고 싶은 한동인 누구나 환영합니다.                                   ",
        ],
        "암스트롱": [
            [13, 2, 10, 5, 13, 2, 0, 15],
            "한동대학교 조정동아리 Armstrong은 2011년에 창설되어 현재까지 활발한 활동을 이어가고 있으며, 매년 7월 경에 열리는 전국대학조정대회를 비롯한 여타 조정 대회에 참가합니다.                                        위 대회에서 메달을 거머쥐기 위하여 학기 중에 실내훈련, 수상훈련을 합니다. 실내 훈련은 매주 2회, 수상 훈련은 매주 1회 실시합니다. 또한, 대학 조정 행사 중 가장 큰 행사인 전국대학조정대회를 앞두고 여름방학 기간을 이용하여 한 달 간 합숙훈련을 실시합니다.                                      한동대학교 유일의 해양 스포츠 동아리 Armstrong에서 함께하고 싶으시다면, 끝까지 함께할 수 있는 협동심과 정신력으로 오시면 됩니다.",
        ],
        "얼리버드": [
            [9, 6, 4, 11, 12, 3, 0, 15],
            "2012년에 창설된 정식 조깅 동아리 얼리버드입니다. \“Early bird catches the worm.\” 이라는 유명한 속담이 있습니다. 일찍 일어나는 새가 벌레를 잡는다면, 한동의 얼리버드는 건강을 잡습니다. 칸트는 이론이 없는 실천은 맹목적이라고 하였습니다. 그래서 얼리버드는 첫째, 아침 일찍 일어나 규칙적인 운동을 함께 하며 더욱 건강하고 멋진 한동인이 되기를 꿈꾸고 있습니다. 둘째, 개인적인 운동은 작심삼일로 끝나는 경우가 많습니다. 또한 불규칙적인 운동은 오히려 피로를 쌓이게 합니다. 함께 뛰면서 서로 이끌어 주며 끈기를 배우고, 결국 일석이조를 만들어 내는 얼리버드가 되려고 합니다. 셋째, 다이나믹한 활동들을 통한 유대감과 우정을 쌓는 것도 얼리버드의 목표입니다.",
        ],
        "천풍해세": [
            [13, 2, 5, 10, 13, 2, 5, 10],
            "한동대학교 태권도동아리 천풍해세(天風海勢)는 태권도를 통한 선교의 비전을 가지고 있는 \‘태권비전\’의 새로운 이름입니다. 한자 그대로 하늘, 바람, 바다의 기세를 의미합니다. 2001년 태권비전으로 시작해서 2009년 천풍해세라는 이름으로 다시 시작하는 저희 동아리는 1주일에 정모 포함3회 모여서 수련을 하고 여름방학과 겨울방학 때 필요에 따라 합숙을 진행합니다. 천풍해세는 태권도를 통해 선교의 비전을 찾고, 함께 운동하면서 어울릴 수 있는 가족 같은 따뜻한 공동체입니다. 또한, 운동 동아리 중 유일하게 자체공연을 진행하므로 공연을 통해 실력을 더욱 향상시키고 싶으신 분들, 무술수련에 관심이 있으신 분 및 규칙적으로 운동을 하면서 다이어트나 근력단련을 하고 싶으신 분들 모두 환영합니다. 특히, ‘군미필+태권도무경험자+1학년\’과 체력을 기르고 싶으신 분들 모두 즐겁게 천풍해세 내에서 활동할 수 있으니, 필히 지원해주시기 바랍니다.",
        ],
        "한검": [
            [9, 6, 3, 12, 3, 12, 0, 15],
            "안녕하세요 한동대학교 유일의 검도동아리 한검(韓劍)입니다. 한검은 기본적으로 운동을 목적으로 하는 공동체로서 같이 운동을 하며 체력증진을 도모합니다. 또한 구성원 간 비전을 공유하고 마음의 고민을 함께 나눌 수 있는 가족 같은 공동체를 지향합니다.                                      검도는 예절을 기본으로 하며, 수련 과정을 통해 집중력과 인내심, 과단성 등 강인한 정신력을 기를 수 있습니다. 또한 검도는 유산소운동과 무산소운동을 병행하기 때문에 체력 증진에 큰 효과를 볼 수 있습니다. 따라서 검도는 심신을 고루 배양시킬 수 있는 운동입니다. 검도는 남녀노소 누구나 쉽게 배울 수 있는 운동으로 나이와 경력에 상관없이 검도를 배우고자 하는 사람이라면 누구나 같이 한검에서 수련할 수 있습니다.                                     그럼 한검과 같이 육체적 정신적으로 성장하는 건강하고 활기 넘치는 학교 생활로 여러분을 초대합니다.",
        ],
        "한방_스윙스": [
            [13, 2, 13, 2, 9, 6, 0, 15],
            "저희는 1997년도에 창설되었고, 2010년까지는 포항시 사회인 야구리그에 참여하다가, 2011년부터는 선린 병원팀과 정기전을 가지고 있습니다. 내년부터는 포스코 리그에 참여할 계획이고, 교내에서는 팀 대항 야구대회인 한방배 야구대회, 학부체육대회 종목인 발야구를 주관하고 있습니다.                                      한방은 16년 전통을 가진 교내 야구동아리로써, 한동대학교에 존재하는 유일의 야구팀입니다. 축구, 농구는 다수의 동아리와 동호회가 존재하지만, 야구는 오직 한방스윙스 하나입니다. 따라서 단순히 공을 던지는 캐치볼이 아닌 진짜 야구를 즐기려면 꼭 한방으로 오세요.",
        ],
        "H-Milan": [
            [12, 3, 13, 2, 9, 6, 0, 15],
            "이탈리아의 유명 축구 클럽인 밀란의 이름을 딴 H.Milan은 1996년도에 동아리로 등록되어, 한동의 역사와 함께한 한동 유일의 축구 동아리입니다.                                       일주일에 2번의 정기 모임을(화요일, 금요일 6-7교시) 갖고 있으며 팀축구와 슈퍼컵 등의 교내 축구 관련 대회에 심판으로 섬기고 있습니다. 또, 장성아동센터와 연계하여 센터 내 아이들과 함께 공을 차며 시간을 보내는 사회봉사활동도 진행하고 있습니다. 이 외에도 포항공대와의 교류전을 통해 포항 내 타대학과 교류를 지속적으로 이어나가려고 하고 있습니다.                                     학기 생활 속에서 모든 것들을 잠시 잊고 함께 땀을 흘리며 교제하는 시간을 갖고자 하시는 분들, 축구 보는 것을 좋아하여 매니저로서 함께하고자 하시는 분들 모두 환영합니다.",
        ],
        "Holy_Rams": [
            [14, 1, 13, 2, 14, 1, 0, 15],
            "Holy Rams는 2011년도에 창단되었으며, 대한민국 미식축구 역사상 처음으로 창단팀으로써의 첫 공식경기를 승리로 시작하여 대구,경북리그에서 총 2승 2패로 11개 팀 중 5위에 들었습니다. Holy Rams는 월,화,목,금 6교시에 연습을 하며 여름방학과 겨울방학에는 멋진 추억을 남길 수 있는 즐거운 합숙훈련을 합니다. 그리고 매 시즌 대구, 경북 미식축구리그에 한동대학교를 대표하여 정식 팀으로 참가합니다.                                      대학교에 입학해 형제보다 소중한 팀원들과 함께 같은 목표를 향해 열정을 쏟아 붓고 청춘을 불태우고 싶다면 주저하지 말고 Holy Rams에 입부 하시는 것을 추천합니다. 정말 평생을 후회없이 가져갈 추억과 감동을 갖게 될 것입니다. 남학우 뿐만 아니라 여학우들도 매니저로써 저희들의 꿈에 동참할 수 있습니다. 많은 지원 바랍니다.\n",
        ],
        "Hoops": [
            [12, 3, 12, 3, 10, 5, 0, 15],
            "Hoops는 1995년 개교와 함께 생긴 학교를 대표하는 유일한 농구동아리입니다. Hoops는 농구를 통한 동료애, 신체의 건강뿐 아니라 건강한 정신 함양및 증진을 목표로 모임하고 있습니다.                                      매년 Hoops배와 HBL(Handong Basketball League), 학부체육대회를 주최하고 정기적인 외부경기 출전 (영남대학교총장배경기, 구미금오공대금오기, 포항공대포바배) 및 친선경기(포항공대와 포항시 농구동호회와 정기전, 교내 타 동호회와의 친선경기)를 참여하고 있습니다. 특히 축제시즌마다 열리는 Hoops배와 학부체육대회는 참가팀만 약 20여개, 참가선수를 따지면 130여명으로 학교차원에서도 큰 행사 중 하나로서 경기기획부터 시작하여 심판관장, 경기기록 및 운영을 모두 동아리 자체적으로 소화하고 있습니다.                                   또한 단순 농구를 즐기기만 하는 것이 아니라 전문적인 선수들의 심판 교육과 매니저들의 경기운영 진행을 교육하고 있습니다. 이번 학기는 특별히 체계적인 훈련을 위하여 정모시간을 대폭 늘려 훈련함으로써 포바배 우승을 목표로 훈련하고 있습니다.                                  운동을 하는 부분은 힘들고 피곤할지도 모르겠지만, 그 가운데 함께 하는 사람들과 느낄 수 있는 동료애와 서로간의 교제는 그 어떤 것보다도 귀한 것이 될 것이라고 확신합니다. 함께 건전한 운동을 즐기며, 즐겁게 교제하기 원합니다.",
        ],
        # 학술(2)
        "펜통": [
            [0, 15, 2, 13, 3, 12, 2, 13],
            "안녕하세요! 저희는 문예창작동아리 펜통입니다! 저희는 매주 글을 쓰고 나누며 서로의 글을 피드백을 하는 활동, 합평을 주로 합니다. 대외활동으로는 전시회를 개최하거나 각자의 글을 모아 회지를 만듭니다.\n사람마다 글을 쓰는 목적은 다양하지만, 글쓰기 그 자체가 각자에게 진솔한 활동이라는 점은 모두 같습니다. 조금은 부끄럽고 민망하지만, 일상에서는 다 알 수 없는 것들. 우리는 그렇게 글을 나누어 서로를 바라보고, 또 알아주길 바라며 글을 씁니다. 이것이 우리 동아리가 떠들썩하지는 않지만 돈독한 이유이자, 특별한 이유입니다.\n사람들은 아름다운 풍경 혹은 상황을 보고 감동해 사진을 찍습니다. 글쓰기도 우리가 사진을 찍는 것처럼 자연스러운 일입니다. 각자의 감동을 어떤 것에 담아내는 것은 생각보다 부끄러운 일이 아닙니다! 보고 듣고 느낀 것을 표현할 자신만의 문장을 찾아본 적이 있는 분이라면 누구나 환영합니다!",
        ],
        "DUDUS": [
            [0, 15, 2, 13, 4, 11, 10, 5],
            "'DUDUS'는 시편 19편 2절의 Day Unto Day Utters Speech의 약자로 \“만물이 하나님이 창조주이심을 선포하여 하나님의 존재를 그대로 드러낸다.\” 라는 뜻을 갖고 있습니다. 저희는 창조신앙의 회복을 목표로 학기 중에 동아리원들과 모여 창조과학에 대해 공부하고, 공부한 것을 토대로 각자의 입장에 대해 토의를 하며 서로의 생각을 공유합니다. 이러한 토의의 과정 및 결과를 미디어 콘텐츠로 생산하여, 대중들에게 창조과학을 알리기 위해 노력하고 있습니다. 또한, 창조과학에 대한 지식들을 위키 백과 형식으로 정리하는 '창조위키' 사역도 진행 중입니다.                                        우리가 하나님을 믿는 가장 근본적인 이유는 성경이 사실이기 때문입니다. 성경이 사실이라는 말은 하나님의 창조 역사와 노아의 홍수 등이 담긴 창세기 1장-11장의 내용도 사실로 받아들인다는 이야기입니다. 창조과학동아리 DUDUS는 창세기 1장-11장부터 전체적인 성경의 내용을 사실로 받아들이고 이를 과학적으로 변증하는 동아리입니다. 진화론에 의해 무너진 신앙의 기초를 창조과학을 통해 회복하고자 하는 열정있는 학우님들을 저희 동아리에 초대합니다.",
        ],
        # 봉사(3)
        "청소년_자유학교": [
            [9, 6, 12, 3, 9, 6, 15, 0],
            "지난 2001년 개교한 청소년 자유학교는 저마다의 이유로 학업을 중단한 포항 지역의 청소년들이 검정고시를 통과할 수 있도록 교육하는 한동대학교의 봉사 동아리이자 대안학교입니다. \‘단 한 명의 학생이라도 있다면 개교하고, 단 한 명의 학생만 남았더라도 폐교하지 않는\’ 청소년 자유학교는 꿈을 이루고 싶은 청소년 누구나에게 열려 있는 학교입니다.                                       청소년 자유학교의 교사진은 전원 한동대학교의 학생들로 구성되어 있으며, 한동의 교수님들과 각계각층의 봉사자분들로 이루어진 선생님들과 함께 학교를 운영하고 있습니다. 자유학교에서는 검정고시 합격을 위한 교과목 수업은 물론, 음악반, 소풍, 체육대회, MT 등 교과서 밖의 지식과 가치를 전할 수 있는 다양한 수업과 행사들이 운영됩니다. 이처럼 선생님들은 아이들이 스스로 자신의 삶을 바꾸고 성장하며, 자신이 가진 최선의 가치를 발견할 수 있도록 다양한 형태와 방법으로 아이들을 교육하고 있습니다.                                    청소년 자유학교는 항상 새로운 선생님들을 기다리고 있습니다. 아이들의 무한한 가능성에 날개를 달아주세요!",
        ],
        "팔레트": [
            [8, 7, 2, 13, 5, 10, 15, 0],
            "한동대학교 팔레트는 경북 포항지역의 주거지에 벽화 그리기 봉사활동을 하는 동아리 입니다. 삭막하고 소외된 지역에 벽화를 그려 줌으로써 지역주민들에게 사랑과 희망을 전달하는 것을 목적으로 합니다. 또한 마을의 미관을 개선할 수 있는 벽화 그리기 활동을 중점적으로 하면서 우리의 손길이 가장 필요한 곳에 그 환경에 적합한 희망의 메시지를 담은 벽화를 그려 소외된 이웃에게 희망을, 낙후된 지역에 활기를 불어 넣어 주는 역할을 담당하고 있습니다. 구체적인 팔레트의 이야기는 아래 주소 [인스타그램]를 참고해주시면 되겠습니다 :)",
        ],
        "피스메이커": [
            [5, 10, 4, 11, 4, 11, 15, 0],
            "포항시에는 아동학대로 인해 자존감이 낮아진 아이들과 결손 및 빈곤의 문제로 어려움을 겪는 아이들이 있습니다. 그런 아이들을 위해 섬김의 자리에서 따뜻한 손길을 내밀고자 합니다. 포항시 아이들이 피스메이커를 통하여 자신과 타인을 사랑하는 방법을 배워서 또 다른 아름다운 공동체원으로 성장하여 사랑과 평화를 다른 세대에 전달할 수 있도록 도와주는 동아리입니다.\n봉사활동은 아이들의 정서 발달과 창의성을 키워줄 수 있는 다양한 활동을 통해서 올바른 가치관 형성에 도움을 주고, 그와 함께 참여하는 선생님과 친구들과의 관계를 통해서 더불어 살아가는 사회에 대해서 가르쳐 줍니다.\n봉사는 지역아동센터와 그룹홈, 멘토링 총 3개 분야에 나눠서 가게 됩니다.\n지역아동센터: 아동이 적절한 보호를 받기 어려운 환경에 놓였을 때, 아동의 권리를 보호하기 위한 봉사활동이 진행됩니다.\n그룹홈: 피해학대 아동들 중 가정에서 분리되어 격리, 보호가 필요한 아동들이 원가족 복귀, 친인척에 의한 보호, 참가 시설 입소 되기 전까지 아동들에게 안정적인 환경을 제공함과 동시에 안정감을 회복할 수 있도록 보조하는 역할을 합니다.\n멘토링: 포항시 아동의 집에 직접 방문하여 학습지도를 주된 목적으로 봉사합니다.",
        ],
    }
    Club_abs = [[] for i in range(35)]

    # 전체 유형
    Type = {
        "AGFY": "열정이 넘치는 뜨거운 당신",
        "AGFM": "대학생활 즐길줄 아는 당신",
        "SGFY": "조용히 다가오는 당신",
        "SGFM": "하나만 파는 당신",
        "AGOY": "가끔씩 나타나는 츤데레인 당신",
        "AGOM": "한번씩 크게 노는 당신",
        "SGOY": "말없이 같이 다니는 친구같은 당신",
        "SGOM": "어쩌다 삘받는 당신",
        "APFY": "부끄러워하지만 말 걸어주면 신나하는 신입생같은 당신",
        "APOY": "활발한 청년 선교사같은 당신",
        "SPFY": "보이지 않게 노력하는 당신",
        "SPOY": "마음씨 따뜻한 당신",
        "APFM": "모임에 진심인 신입생 당신",
        "APOM": "고독을 즐기는 신입생 당신",
        "SPFM": "침묵속에서 열심인 당신",
        "SPOM": "느낌있는 낭만을 아는 당신",
    }

    MBTI = []
    # 질문 12개
    # 외향성
    Strong_Yes = "5"
    Yes = "4"
    Soso = "3"
    No = "2"
    Strong_No = "1"

    A1 = request.args.get("A1")
    A2 = request.args.get("A2")
    A3 = request.args.get("A3")
    G1 = request.args.get("G1")
    G2 = request.args.get("G2")
    G3 = request.args.get("G3")
    F1 = request.args.get("F1")
    F2 = request.args.get("F2")
    F3 = request.args.get("F3")
    Y1 = request.args.get("Y1")
    Y2 = request.args.get("Y2")
    Y3 = request.args.get("Y3")

    ask = [A1, A2, A3, G1, G2, G3, F1, F2, F3, Y1, Y2, Y3]

    # 각 영역 유형 분석
    def analyze(ind, length):
        var1 = 0
        for i in range(ind, ind + length):
            if ask[i] == Strong_Yes:
                var1 += 5
            elif ask[i] == Yes:
                var1 += 4
            elif ask[i] == Soso:
                var1 += 3
            elif ask[i] == No:
                var1 += 2
            elif ask[i] == Strong_No:
                var1 += 1
        return var1

    Activeness = analyze(0, 3)
    Static = 15 - Activeness

    Group = analyze(3, 3)
    Personal = 15 - Group

    Frequently = analyze(6, 3)
    Occasionally = 15 - Frequently

    You = analyze(9, 3)
    Me = 15 - You

    # 동아리 수
    C_num = (
        len(C_Perform)
        + len(C_Exhibition)
        + len(C_Sport)
        + len(C_Scholarship)
        + len(C_Volunteer)
    )

    Club_abs = [0] * C_num

    # 동아리별 학생유형과의 절대값 계산
    for j in range(C_num):
        if j < len(C_Perform):
            club_data = C_Perform
        elif j < len(C_Perform) + len(C_Exhibition):
            club_data = C_Exhibition
        elif j < len(C_Perform) + len(C_Exhibition) + len(C_Sport):
            club_data = C_Sport
        elif j < len(C_Perform) + len(C_Exhibition) + len(C_Sport) + len(C_Scholarship):
            club_data = C_Scholarship
        else:
            club_data = C_Volunteer

        key = list(club_data.keys())[j % len(club_data)]
        values = club_data[key]

        abs_difference = (
            abs(Activeness - values[0])
            + abs(Group - values[2])
            + abs(Frequently - values[4])
            + abs(You - values[6])
        )
        Club_abs[j] = abs_difference

    # 작은순으로 3개의 절대값

    Min1 = min(Club_abs)
    Min2 = min(n for n in Club_abs if n != Min1)
    Min3 = min(n for n in Club_abs if n != Min1 and n != Min2)

    # 절대값이 같은 동아리들 넣을 리스트
    Min1_list = []
    Min2_list = []
    Min3_list = []
    # index
    Min1_d = []
    Min2_d = []
    Min3_d = []

    # 같은 절대값이면 리스트에 추가
    for k in range(C_num):
        if Club_abs[k] == Min1:
            Min1_list.append(list(total_c.keys())[k])
            Min1_d.append(k)
        elif Club_abs[k] == Min2:
            Min2_list.append(list(total_c.keys())[k])
            Min2_d.append(k)
        elif Club_abs[k] == Min3:
            Min3_list.append(list(total_c.keys())[k])
            Min3_d.append(k)
    # print(Min1_d, Min2_d, Min3_d)
    # 동아리 설명
    c_list = []
    for l in range(35):
        c_list.append(list(total_c.values())[l])

    # 최종 성격 분석
    if Activeness > Static:
        MBTI.append("A")
        Activeness = Activeness / (Activeness + Static) * 100
        Static = 100 - Activeness
    else:
        MBTI.append("S")
        Static = Static / (Activeness + Static) * 100
        Activeness = 100 - Static

    if Group > Personal:
        MBTI.append("G")
        Group = Group / (Group + Personal) * 100
        Personal = 100 - Group
    else:
        MBTI.append("P")
        Personal = Personal / (Group + Personal) * 100
        Group = 100 - Personal

    if Frequently > Occasionally:
        MBTI.append("F")
        Frequently = Frequently / (Frequently + Occasionally) * 100
        Occasionally = 100 - Frequently
    else:
        MBTI.append("O")
        Occasionally = Occasionally / (Frequently + Occasionally) * 100
        Frequently = 100 - Occasionally

    if You > Me:
        MBTI.append("Y")
        You = You / (You + Me) * 100
        Me = 100 - You
    else:
        MBTI.append("M")
        Me = Me / (You + Me) * 100
        You = 100 - Me

    MBTI_1 = "".join(MBTI)

    len01 = len(Min1_d)
    len02 = len(Min2_d)
    len03 = len(Min3_d)

    len1 = len(Min1_list)
    len2 = len(Min2_list)
    len3 = len(Min3_list)

    Type_1 = Type[MBTI_1]
    Activeness = round(Activeness)
    Static = round(Static)
    Group = round(Group)
    Personal = round(Personal)
    Frequently = round(Frequently)
    Occasionally = round(Occasionally)
    You = round(You)
    Me = round(Me)
    return render_template(
        "/club_find/club_result.html",
        Min1_list=Min1_list,
        Min2_list=Min2_list,
        Min3_list=Min3_list,
        MBTI_1=MBTI_1,
        Type_1=Type_1,
        Activeness=Activeness,
        Static=Static,
        Group=Group,
        Personal=Personal,
        Frequently=Frequently,
        Occasionally=Occasionally,
        You=You,
        Me=Me,
        Min1_d=Min1_d,
        Min2_d=Min2_d,
        Min3_d=Min3_d,
        c_list=c_list,
        len01=len01,
        len02=len02,
        len03=len03,
        len1=len1,
        len2=len2,
        len3=len3,
    )


# 동아리 리뷰창 시작
#
#
# /club_goto_review
# /club_gotolook_review
# 아직 안함.
#
#
#
#

# 음식 리뷰창 시작


@application01.route("/food_recommand01")
def food_recommand01():
    return render_template("/review_food01/food_recommand01.html")


@application01.route("/food_recommand_photo")
def food_recommand_photo():
    food = request.args.get("food")
    location = request.args.get("location")
    star = request.args.get("star")
    review = request.args.get("review")

    if star == "1":
        _star_ = 1
    elif star == "2":
        _star_ = 2
    elif star == "3":
        _star_ = 3
    elif star == "4":
        _star_ = 4
    else:
        _star_ = 5

    food_recommand.save(food, location, _star_, review)
    return render_template("/review_food01/food_recommand_photo.html")


@application01.route("/upload_done", methods=["POST"])
def upload_done():
    uploaded_files = request.files["file01"]
    uploaded_files.save("static/img/{}.jpeg".format(food_recommand.now_index01()))
    # return redirect(url_for("food"))
    return render_template("/review_food01/upload_done.html")


@application01.route("/look_recommand01")
def look_recommand():
    food_list = food_recommand.load_list01()
    length = len(food_list)
    return render_template(
        "/review_food01/look_recommand01.html", food_list=food_list, length=length
    )


@application01.route("/food_info/<int:index>/")
def food_info(index):
    food_info = food_recommand.load_food01(index)
    food = food_info["food"]
    location = food_info["location"]
    _star_ = food_info["_star_"]
    review = food_info["review"]
    photo = f"img/{index}.jpeg"

    return render_template(
        "/review_food01/food_info.html",
        food=food,
        location=location,
        _star_=_star_,
        photo=photo,
        review=review,
    )


# 학교 음식 리뷰 연결


@application01.route("/food_recommand02")
def food_recommand02():
    return render_template("/review_food02/food_recommand02.html")


# 예소드 작성 파트


@application01.route("/yes_recommand")
def yes_recommand():
    return render_template("/review_food02/예소드/yes_recommand.html")


@application01.route("/yes_recommand_photo")
def yes_recommand_photo():
    name = request.args.get("name")
    cost = request.args.get("cost")
    star = request.args.get("star")
    foodpoint = request.args.get("foodpoint")
    review = request.args.get("review")

    if star == "1":
        _star_ = 1
    elif star == "2":
        _star_ = 2
    elif star == "3":
        _star_ = 3
    elif star == "4":
        _star_ = 4
    else:
        _star_ = 5
    if foodpoint == "n":
        _foodpoint_ = "불가능"
    else:
        _foodpoint_ = "가능"

    food_recommand.yes_save(name, cost, _star_, _foodpoint_, review)
    return render_template("/review_food02/예소드/yes_recommand_photo.html")


@application01.route("/yes_upload_done", methods=["POST"])
def yes_upload_done():
    uploaded_files = request.files["yes_file"]
    uploaded_files.save(
        "static/yes_img/{}.jpeg".format(food_recommand.yes_now_index01())
    )
    # return redirect(url_for("food"))
    return render_template("/review_food01/upload_done.html")


#  예소드 작성 파트2


@application01.route("/yes_look_recommand01")
def yes_look_recommand01():
    food_list = food_recommand.yes_load_list01()
    length = len(food_list)
    return render_template(
        "/review_food02/예소드/yes_look_recommand01.html",
        food_list=food_list,
        length=length,
    )


@application01.route("/yes_food_info/<int:index>/")
def yes_food_info(index):
    food_info = food_recommand.yes_load_food01(index)
    name = food_info["name"]
    cost = food_info["cost"]
    _star_ = food_info["_star_"]
    _foodpoint_ = food_info["foodpoint"]
    review = food_info["review"]
    photo = f"yes_img/{index}.jpeg"

    return render_template(
        "/review_food02/예소드/yes_food_info.html",
        name=name,
        cost=cost,
        _star_=_star_,
        photo=photo,
        _foodpoint_=_foodpoint_,
        review=review,
    )


# 드랍탑 작성 파트


@application01.route("/drop_recommand")
def drop_recommand():
    return render_template("/review_food02/드랍탑/drop_recommand.html")


@application01.route("/drop_recommand_photo")
def drop_recommand_photo():
    name = request.args.get("name")
    cost = request.args.get("cost")
    star = request.args.get("star")
    foodpoint = request.args.get("foodpoint")
    review = request.args.get("review")

    if star == "1":
        _star_ = 1
    elif star == "2":
        _star_ = 2
    elif star == "3":
        _star_ = 3
    elif star == "4":
        _star_ = 4
    else:
        _star_ = 5
    if foodpoint == "n":
        _foodpoint_ = "불가능"
    else:
        _foodpoint_ = "가능"

    food_recommand.drop_save(name, cost, _star_, _foodpoint_, review)
    return render_template("/review_food02/드랍탑/drop_recommand_photo.html")


@application01.route("/drop_upload_done", methods=["POST"])
def drop_upload_done():
    uploaded_files = request.files["drop_file"]
    uploaded_files.save(
        "static/drop_img/{}.jpeg".format(food_recommand.drop_now_index01())
    )
    # return redirect(url_for("food"))
    return render_template("/review_food01/upload_done.html")


#  드랍탑 작성 파트2


@application01.route("/drop_look_recommand01")
def drop_look_recommand01():
    food_list = food_recommand.drop_load_list01()
    length = len(food_list)
    return render_template(
        "/review_food02/드랍탑/drop_look_recommand01.html",
        food_list=food_list,
        length=length,
    )


@application01.route("/drop_food_info/<int:index>/")
def drop_food_info(index):
    food_info = food_recommand.drop_load_food01(index)
    name = food_info["name"]
    cost = food_info["cost"]
    _star_ = food_info["_star_"]
    _foodpoint_ = food_info["foodpoint"]
    review = food_info["review"]
    photo = f"drop_img/{index}.jpeg"

    return render_template(
        "/review_food02/드랍탑/drop_food_info.html",
        name=name,
        cost=cost,
        _star_=_star_,
        photo=photo,
        _foodpoint_=_foodpoint_,
        review=review,
    )


# 학관 작성 파트


@application01.route("/hak_recommand")
def hak_recommand():
    return render_template("/review_food02/학관/hak_recommand.html")


@application01.route("/hak_recommand_photo")
def hak_recommand_photo():
    name = request.args.get("name")
    cost = request.args.get("cost")
    star = request.args.get("star")
    foodpoint = request.args.get("foodpoint")
    review = request.args.get("review")

    if star == "1":
        _star_ = 1
    elif star == "2":
        _star_ = 2
    elif star == "3":
        _star_ = 3
    elif star == "4":
        _star_ = 4
    else:
        _star_ = 5
    if foodpoint == "n":
        _foodpoint_ = "불가능"
    else:
        _foodpoint_ = "가능"

    food_recommand.hak_save(name, cost, _star_, _foodpoint_, review)
    return render_template("/review_food02/학관/hak_recommand_photo.html")


@application01.route("/hak_upload_done", methods=["POST"])
def hak_upload_done():
    uploaded_files = request.files["hak_file"]
    uploaded_files.save(
        "static/hak_img/{}.jpeg".format(food_recommand.hak_now_index01())
    )
    # return redirect(url_for("food"))
    return render_template("/review_food01/upload_done.html")


#  학관 작성 파트2


@application01.route("/hak_look_recommand01")
def hak_look_recommand01():
    food_list = food_recommand.hak_load_list01()
    length = len(food_list)
    return render_template(
        "/review_food02/학관/hak_look_recommand01.html",
        food_list=food_list,
        length=length,
    )


@application01.route("/hak_food_info/<int:index>/")
def hak_food_info(index):
    food_info = food_recommand.hak_load_food01(index)
    name = food_info["name"]
    cost = food_info["cost"]
    _star_ = food_info["_star_"]
    _foodpoint_ = food_info["foodpoint"]
    review = food_info["review"]
    photo = f"hak_img/{index}.jpeg"

    return render_template(
        "/review_food02/학관/hak_food_info.html",
        name=name,
        cost=cost,
        _star_=_star_,
        photo=photo,
        _foodpoint_=_foodpoint_,
        review=review,
    )


# 라운지 작성 파트


@application01.route("/rog_recommand")
def rog_recommand():
    return render_template("/review_food02/라운지/rog_recommand.html")


@application01.route("/rog_recommand_photo")
def rog_recommand_photo():
    name = request.args.get("name")
    cost = request.args.get("cost")
    star = request.args.get("star")
    foodpoint = request.args.get("foodpoint")
    review = request.args.get("review")

    if star == "1":
        _star_ = 1
    elif star == "2":
        _star_ = 2
    elif star == "3":
        _star_ = 3
    elif star == "4":
        _star_ = 4
    else:
        _star_ = 5
    if foodpoint == "n":
        _foodpoint_ = "불가능"
    else:
        _foodpoint_ = "가능"

    food_recommand.rog_save(name, cost, _star_, _foodpoint_, review)
    return render_template("/review_food02/라운지/rog_recommand_photo.html")


@application01.route("/rog_upload_done", methods=["POST"])
def rog_upload_done():
    uploaded_files = request.files["rog_file"]
    uploaded_files.save(
        "static/rog_img/{}.jpeg".format(food_recommand.rog_now_index01())
    )
    # return redirect(url_for("food"))
    return render_template("/review_food01/upload_done.html")


#  라운지 작성 파트2


@application01.route("/rog_look_recommand01")
def rog_look_recommand01():
    food_list = food_recommand.rog_load_list01()
    length = len(food_list)
    return render_template(
        "/review_food02/라운지/rog_look_recommand01.html",
        food_list=food_list,
        length=length,
    )


@application01.route("/rog_food_info/<int:index>/")
def rog_food_info(index):
    food_info = food_recommand.rog_load_food01(index)
    name = food_info["name"]
    cost = food_info["cost"]
    _star_ = food_info["_star_"]
    _foodpoint_ = food_info["foodpoint"]
    review = food_info["review"]
    photo = f"rog_img/{index}.jpeg"

    return render_template(
        "/review_food02/라운지/rog_food_info.html",
        name=name,
        cost=cost,
        _star_=_star_,
        photo=photo,
        _foodpoint_=_foodpoint_,
        review=review,
    )


# 맘스 작성 파트


@application01.route("/moms_recommand")
def moms_recommand():
    return render_template("/review_food02/맘스/moms_recommand.html")


@application01.route("/moms_recommand_photo")
def moms_recommand_photo():
    name = request.args.get("name")
    cost = request.args.get("cost")
    star = request.args.get("star")
    foodpoint = request.args.get("foodpoint")
    review = request.args.get("review")

    if star == "1":
        _star_ = 1
    elif star == "2":
        _star_ = 2
    elif star == "3":
        _star_ = 3
    elif star == "4":
        _star_ = 4
    else:
        _star_ = 5
    if foodpoint == "n":
        _foodpoint_ = "불가능"
    else:
        _foodpoint_ = "가능"

    food_recommand.moms_save(name, cost, _star_, _foodpoint_, review)
    return render_template("/review_food02/맘스/moms_recommand_photo.html")


@application01.route("/moms_upload_done", methods=["POST"])
def moms_upload_done():
    uploaded_files = request.files["moms_file"]
    uploaded_files.save(
        "static/moms_img/{}.jpeg".format(food_recommand.moms_now_index01())
    )
    # return redirect(url_for("food"))
    return render_template("/review_food01/upload_done.html")


#  맘스 작성 파트2


@application01.route("/moms_look_recommand01")
def moms_look_recommand01():
    food_list = food_recommand.moms_load_list01()
    length = len(food_list)
    return render_template(
        "/review_food02/맘스/moms_look_recommand01.html",
        food_list=food_list,
        length=length,
    )


@application01.route("/moms_food_info/<int:index>/")
def moms_food_info(index):
    food_info = food_recommand.moms_load_food01(index)
    name = food_info["name"]
    cost = food_info["cost"]
    _star_ = food_info["_star_"]
    _foodpoint_ = food_info["foodpoint"]
    review = food_info["review"]
    photo = f"moms_img/{index}.jpeg"

    return render_template(
        "/review_food02/맘스/moms_food_info.html",
        name=name,
        cost=cost,
        _star_=_star_,
        photo=photo,
        _foodpoint_=_foodpoint_,
        review=review,
    )


# 명성 작성 파트


@application01.route("/msong_recommand")
def msong_recommand():
    return render_template("/review_food02/명성/msong_recommand.html")


@application01.route("/msong_recommand_photo")
def msong_recommand_photo():
    name = request.args.get("name")
    cost = request.args.get("cost")
    star = request.args.get("star")
    foodpoint = request.args.get("foodpoint")
    review = request.args.get("review")

    if star == "1":
        _star_ = 1
    elif star == "2":
        _star_ = 2
    elif star == "3":
        _star_ = 3
    elif star == "4":
        _star_ = 4
    else:
        _star_ = 5
    if foodpoint == "n":
        _foodpoint_ = "불가능"
    else:
        _foodpoint_ = "가능"

    food_recommand.msong_save(name, cost, _star_, _foodpoint_, review)
    return render_template("/review_food02/명성/msong_recommand_photo.html")


@application01.route("/msong_upload_done", methods=["POST"])
def msong_upload_done():
    uploaded_files = request.files["msong_file"]
    uploaded_files.save(
        "static/msong_img/{}.jpeg".format(food_recommand.msong_now_index01())
    )
    # return redirect(url_for("food"))
    return render_template("/review_food01/upload_done.html")


#  명성 작성 파트2


@application01.route("/msong_look_recommand01")
def msong_look_recommand01():
    food_list = food_recommand.msong_load_list01()
    length = len(food_list)
    return render_template(
        "/review_food02/명성/msong_look_recommand01.html",
        food_list=food_list,
        length=length,
    )


@application01.route("/msong_food_info/<int:index>/")
def msong_food_info(index):
    food_info = food_recommand.msong_load_food01(index)
    name = food_info["name"]
    cost = food_info["cost"]
    _star_ = food_info["_star_"]
    _foodpoint_ = food_info["foodpoint"]
    review = food_info["review"]
    photo = f"msong_img/{index}.jpeg"

    return render_template(
        "/review_food02/명성/msong_food_info.html",
        name=name,
        cost=cost,
        _star_=_star_,
        photo=photo,
        _foodpoint_=_foodpoint_,
        review=review,
    )


#
#
#
#
#
#
# 동아리 프로그램 시작


# 동아리 작성 파트


@application01.route("/club_recommand")
def club_recommand():
    return render_template("/club_review/club_recommand.html")


@application01.route("/club_recommand_photo")
def club_recommand_photo():
    name = request.args.get("name")
    cost = request.args.get("cost")
    star = request.args.get("star")
    stage = request.args.get("stage")
    review = request.args.get("review")

    if star == "1":
        _star_ = 1
    elif star == "2":
        _star_ = 2
    elif star == "3":
        _star_ = 3
    elif star == "4":
        _star_ = 4
    else:
        _star_ = 5
    if stage == "n":
        _stage_ = "없음"
    else:
        _stage_ = "있음"

    food_recommand.club_save(name, cost, _star_, _stage_, review)
    return render_template("/club_review/club_recommand_photo.html")


@application01.route("/club_upload_done", methods=["POST"])
def club_upload_done():
    uploaded_files = request.files["club_file"]
    uploaded_files.save(
        "static/club_img/{}.jpeg".format(food_recommand.club_now_index01())
    )
    return render_template("/club_review/club_upload_done.html")


#  동아리 작성 파트2


@application01.route("/club_look_recommand01")
def club_look_recommand01():
    club_list = food_recommand.club_load_list01()
    length = len(club_list)
    return render_template(
        "/club_review/club_look_recommand01.html",
        club_list=club_list,
        length=length,
    )


@application01.route("/club_info/<int:index>/")
def club_info(index):
    club_info = food_recommand.club_load_club01(index)
    name = club_info["name"]
    cost = club_info["cost"]
    _star_ = club_info["_star_"]
    stage = club_info["stage"]
    review = club_info["review"]
    photo = f"club_img/{index}.jpeg"

    return render_template(
        "/club_review/club_info.html",
        name=name,
        cost=cost,
        _star_=_star_,
        photo=photo,
        stage=stage,
        review=review,
    )


if __name__ == "__main__":
    application01.run(host="0.0.0.0")
