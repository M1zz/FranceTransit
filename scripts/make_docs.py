#!/usr/bin/env python3
"""docs/ 의 소개 · 지원 · 개인정보 페이지를 만든다 (GitHub Pages).

한국어는 docs/, 나머지 언어는 docs/<언어>/. 글은 모두 TEXT[언어] 한 곳에 있다.

    python3 scripts/make_docs.py
"""
from pathlib import Path

REPO = 'FranceTransit'
BASE = f"https://m1zz.github.io/{REPO}/"
DOCS = Path(__file__).resolve().parent.parent / "docs"
MAIL = '<a href="mailto:leeo@kakao.com">leeo@kakao.com</a>'
SOURCE = '<a href="https://github.com/M1zz/FranceTransit">%s</a>'
# 출처 표기는 원문 그대로 둔다. 뒤에 붙는 설명(credit_note)만 언어마다 쓴다.
CREDIT = 'Map data from OpenStreetMap, © OpenStreetMap contributors, available under the <a href="https://www.openstreetmap.org/copyright">Open Database License</a>.'

# 언어마다 같은 열쇠를 채운다.
#   pages: (홈, 지원, 개인정보 처리방침) 이름. 지원 · 개인정보 쪽의 제목으로도 쓴다.
#   privacy_cards: (제목, 문단…) 다섯 장. 공용 절(scripts/privacy-kit.<언어>.html) 뒤에 온다.
TEXT = {
    "ko": {
        "dir": "", "name": "한국어", "app": "프랑스길찾기",
        "tagline": "파리 지하철, 어느 행선지를 타야 할까",
        "headline": "파리 지하철, 표지판의 행선지로 알려 드려요",
        "lead": "출발역과 도착역을 고르면 타는 노선과 표지판에 적힌 행선지를 알려 드립니다.",
        "sign_eyebrow": "MÉTRO 1", "sign_big": "La Défense 방면을 타세요",
        "icon_alt": "프랑스길찾기 앱 아이콘", "nav_label": "페이지", "lang_label": "언어",
        "pages": ("홈", "지원", "개인정보 처리방침"),
        "contact": f"궁금한 점이나 틀린 역 정보는 {MAIL} 으로 보내 주세요.",
        "credit_title": "자료 출처",
        "credit_note": "앱에 든 노선 자료(network.json)는 OpenStreetMap 에서 뽑은 것이며 같은 Open Database License 로 " + SOURCE % "공개 저장소" + "에서 받을 수 있습니다.",
        "features": [
            ("표지판 그대로", "파리 지하철은 방향을 종착역 이름으로 적습니다. 내 역에 가는 방면을 표지판에 적힌 프랑스어 그대로 보여 드립니다."),
            ("갈라지는 노선", "중간에 갈라지는 노선은 내 역에 가는 쪽의 행선지만 골라 드립니다."),
            ("처음 타는 분께", "표를 사는 곳, 개찰구를 지나는 법, Direction 과 Sortie 같은 표지판 말의 뜻을 차례로 알려 드립니다."),
            ("공항과 가 볼 곳", "역 이름을 몰라도 됩니다. 샤를 드골 공항, 에펠탑, 루브르 박물관처럼 가려는 곳의 이름으로 역을 고릅니다."),
            ("읽는 소리", "역 이름 아래에 한글로 읽은 소리를 함께 보여 드립니다. 일본어, 중국어, 영어로 쓰는 분께는 그 글자로 보여 드립니다."),
            ("노선과 지도", "메트로와 RER 노선, 역을 노선 색 그대로 목록과 지도에서 볼 수 있습니다."),
            ("인터넷 없이", "노선 정보가 앱 안에 있어 지하에서도 길을 찾습니다."),
        ],
        "support_lead": "자주 묻는 질문을 먼저 확인해 보세요.",
        "faq": [
            ("어느 열차를 타야 하나요?", "출발역과 도착역을 고르면 타는 노선과 전광판에 뜨는 행선지를 알려 드립니다. RER 은 열차마다 서는 역이 다를 수 있으니 승강장 전광판에서 내 역에 불이 켜져 있는지도 확인해 주세요."),
            ('"이 역까지만 가는 열차도 돼요"는 무엇인가요?', "끝까지 가지 않고 중간에서 끝나는 열차도 내릴 역을 지나면 타도 됩니다. 그런 행선지를 함께 보여 드립니다."),
            ("시간이 실제와 달라요", "걸리는 시간은 역 사이 거리로 어림한 값입니다. 실제 시간표와 운행 상황은 역의 안내를 따라 주세요."),
            ("요금은 안 나오나요?", "아직 없습니다. 요금은 다음 업데이트에 넣을 예정입니다."),
            ("공사나 운행 변경도 알려 주나요?", "아니요. 실시간 운행 정보는 다루지 않습니다. 주말과 밤에는 운행이 바뀔 수 있으니 역의 안내를 함께 확인해 주세요."),
            ("인터넷이 없어도 되나요?", "네. 노선과 역 정보가 앱 안에 들어 있어 길찾기는 인터넷 없이 됩니다. 지도 탭의 배경 지도만 인터넷이 필요합니다."),
            ("역이나 노선이 틀렸어요", "앱의 정보 탭에서 의견 보내기로 알려 주시거나 메일로 보내 주시면 다음 업데이트에 고치겠습니다."),
        ],
        "privacy_desc": "프랑스길찾기는 개인정보를 모으지 않습니다.",
        "privacy_lead": "프랑스길찾기는 계정, 광고, 추적이 없습니다. 위치와 카메라도 쓰지 않습니다.",
        "privacy_cards": [
            ("위치 · 카메라", "이 앱은 위치와 카메라를 쓰지 않습니다. 권한을 묻지 않습니다."),
            ("기기에 남는 것", "마지막으로 고른 출발역과 도착역, 마지막으로 본 탭이 기기 안에 남습니다. 앱을 지우면 함께 지워집니다."),
            ("지도", "지도 탭은 Apple 지도를 씁니다. 지도를 그리는 데 필요한 요청은 Apple 의 개인정보 처리방침을 따릅니다."),
            ("의견 보내기", "앱에서 의견을 보내면 그 내용을 받습니다. 답장받을 이름과 이메일은 적었을 때만 받으며, 답하는 데만 씁니다."),
            ("바뀔 때", "이 방침이 바뀌면 이 페이지에 먼저 알립니다.", "시행일: 2026년 12월 30일"),
        ],
    },
    "en": {
        "dir": "en/", "name": "English", "app": "France Transit",
        "tagline": "Paris metro, by the destination on the sign",
        "headline": "Know which Paris metro train is yours",
        "lead": "Pick two stations and see the line to take and the destination written on the platform sign.",
        "sign_eyebrow": "MÉTRO 1", "sign_big": "Take the train towards La Défense",
        "icon_alt": "France Transit app icon", "nav_label": "Pages", "lang_label": "Language",
        "pages": ("Home", "Support", "Privacy Policy"),
        "contact": f"Questions or wrong station info? Email {MAIL}.",
        "credit_title": "Data sources",
        "credit_note": "The network data in the app (network.json) is extracted from OpenStreetMap and is available under the same Open Database License from the " + SOURCE % "public repository" + ".",
        "features": [
            ("Matches the sign", "Paris signs give the direction as the name of the last stop. The app shows the direction that reaches your stop, in French as written on the sign."),
            ("Branching lines", "Where a line splits, the app picks only the destinations on your branch."),
            ("First-time rider guide", "Where to buy a ticket, how the gates work, and what sign words such as Direction and Sortie mean, one step at a time."),
            ("Airports and sights", "No need to know the station name. Choose a station by the place you are heading to, such as Charles de Gaulle Airport, the Eiffel Tower or the Louvre."),
            ("How to say it", "A pronunciation guide appears under each station name, written for English speakers. Korean, Japanese and Chinese readers see it in their own script."),
            ("Lines and map", "Browse metro and RER lines and stations in their line colours, as a list or on a map."),
            ("Works offline", "Network data is stored in the app, so it works underground."),
        ],
        "support_lead": "Check the common questions first.",
        "faq": [
            ("Which train should I take?", "Pick where you start and where you are going. The app shows the line to take and the destination shown on the platform sign. RER trains do not all stop at every station, so also check that your stop is lit on the platform board."),
            ('What does "Trains that end at these stations work too" mean?', "Some trains stop short of the end of the line. If they still pass your stop, you can board them. The app lists those destinations as well."),
            ("The times do not match reality", "Journey times are estimates based on the distance between stations. For real timetables and service changes, follow the notices in the station."),
            ("Does it show fares?", "Not yet. Fares are planned for a later update."),
            ("Does it know about closures or service changes?", "No. The app has no live service information. Service can change at night and on weekends, so check station notices too."),
            ("Does it work offline?", "Yes. Lines and stations are stored in the app, so route finding works without a connection. Only the background map in the Map tab needs the internet."),
            ("A station or line is wrong", "Send feedback from the About tab in the app, or email us, and it will be fixed in the next update."),
        ],
        "privacy_desc": "France Transit does not collect personal information.",
        "privacy_lead": "France Transit has no accounts, no ads and no tracking. It does not use your location or camera.",
        "privacy_cards": [
            ("Location and camera", "This app does not use your location or camera, and never asks for those permissions."),
            ("What stays on your device", "The last stations you picked and the last tab you viewed stay on your device. Deleting the app removes them."),
            ("Maps", "The Map tab uses Apple Maps. Requests needed to draw the map are covered by Apple's privacy policy."),
            ("Sending feedback", "When you send feedback from the app, we receive what you wrote. A name and email are received only if you enter them, and are used only to reply."),
            ("Changes", "If this policy changes, this page is updated first.", "Effective: December 30, 2026"),
        ],
    },
    "ja": {
        "dir": "ja/", "name": "日本語", "app": "フランス路線ナビ",
        "tagline": "パリの地下鉄、どの行き先に乗ればいい？",
        "headline": "パリの地下鉄を、案内表示の行き先でご案内",
        "lead": "出発駅と到着駅を選ぶと、乗る路線と案内表示に書かれた行き先がわかります。",
        "sign_eyebrow": "MÉTRO 1", "sign_big": "La Défense 方面に乗ります",
        "icon_alt": "フランス路線ナビのアプリアイコン", "nav_label": "ページ", "lang_label": "言語",
        "pages": ("ホーム", "サポート", "プライバシーポリシー"),
        "contact": f"ご質問や駅情報の誤りは {MAIL} までお知らせください。",
        "credit_title": "データの出典",
        "credit_note": "アプリに収録した路線データ（network.json）は OpenStreetMap から抽出したもので、同じ Open Database License のもと" + SOURCE % "公開リポジトリ" + "で入手できます。",
        "features": [
            ("案内表示のとおりに", "パリの地下鉄は、方向を終点の駅名で示します。降りる駅へ向かう方面を、案内表示に書かれたフランス語のまま表示します。"),
            ("分岐する路線", "途中で分岐する路線では、降りる駅を通る行き先だけを選んで表示します。"),
            ("はじめて乗る方へ", "きっぷを買う場所、改札の通り方、Direction や Sortie といった案内表示の言葉の意味を、順を追って説明します。"),
            ("空港と観光スポット", "駅名を知らなくても大丈夫です。シャルル・ド・ゴール空港、エッフェル塔、ルーヴル美術館など、行きたい場所の名前から駅を選べます。"),
            ("駅名の読み方", "駅名の下に、カタカナの読み方を表示します。"),
            ("路線と地図", "メトロと RER の路線や駅を、路線カラーのまま一覧と地図で確認できます。"),
            ("オフラインで使える", "路線データはアプリに入っているので、地下でもルートを調べられます。"),
        ],
        "support_lead": "まずはよくある質問をご確認ください。",
        "faq": [
            ("どの列車に乗ればいいですか？", "出発駅と到着駅を選ぶと、乗る路線と、ホームの案内表示に出る行き先がわかります。RER は列車によって停まる駅が違うことがあるので、ホームの表示で降りる駅が点灯しているかも確認してください。"),
            ("「この駅止まりの列車でも大丈夫です」とは？", "終点まで行かずに途中の駅で終わる列車でも、降りる駅を通るなら乗って大丈夫です。そうした行き先もあわせて表示します。"),
            ("所要時間が実際と違います", "所要時間は駅間の距離から計算した目安です。実際の時刻表や運行状況は、駅の案内に従ってください。"),
            ("運賃は表示されませんか？", "まだありません。運賃は今後のアップデートで追加する予定です。"),
            ("工事や運行の変更もわかりますか？", "いいえ。リアルタイムの運行情報は扱っていません。週末や夜間は運行が変わることがあるので、駅の案内もあわせてご確認ください。"),
            ("インターネットがなくても使えますか？", "はい。路線と駅のデータはアプリに入っているので、ルート検索はオフラインで使えます。インターネットが必要なのは、マップタブの背景地図だけです。"),
            ("駅や路線が間違っています", "アプリの情報タブからご意見を送るか、メールでお知らせください。次のアップデートで修正します。"),
        ],
        "privacy_desc": "フランス路線ナビは個人情報を集めません。",
        "privacy_lead": "フランス路線ナビには、アカウントも広告もトラッキングもありません。位置情報とカメラも使いません。",
        "privacy_cards": [
            ("位置情報とカメラ", "このアプリは位置情報とカメラを使いません。許可を求めることもありません。"),
            ("端末に残るもの", "最後に選んだ出発駅と到着駅、最後に開いたタブが端末に残ります。アプリを削除すると一緒に消えます。"),
            ("地図", "マップタブは Apple のマップを使います。地図の表示に必要な通信には、Apple のプライバシーポリシーが適用されます。"),
            ("ご意見の送信", "アプリからご意見を送ると、その内容を受け取ります。返信用のお名前とメールアドレスは、入力された場合にのみ受け取り、返信のためだけに使います。"),
            ("変更について", "このポリシーを変更するときは、まずこのページでお知らせします。", "施行日: 2026年12月30日"),
        ],
    },
    "zh-Hans": {
        "dir": "zh-Hans/", "name": "简体中文", "app": "法国地铁指南",
        "tagline": "巴黎地铁，该坐开往哪里的车？",
        "headline": "巴黎地铁，照着站牌上的终点站坐车",
        "lead": "选好出发站和到达站，就能知道该坐哪条线，以及站牌上写的是哪个终点站。",
        "sign_eyebrow": "MÉTRO 1", "sign_big": "请乘坐开往 La Défense 方向的列车",
        "icon_alt": "法国地铁指南 App 图标", "nav_label": "页面", "lang_label": "语言",
        "pages": ("首页", "支持", "隐私政策"),
        "contact": f"有疑问，或发现车站信息有误，请发邮件至 {MAIL}。",
        "credit_title": "数据来源",
        "credit_note": "App 内的线路数据（network.json）提取自 OpenStreetMap，并以相同的 Open Database License 在" + SOURCE % "公开代码仓库" + "提供下载。",
        "features": [
            ("和站牌一模一样", "巴黎地铁用终点站的名字表示方向。App 会按站牌上的法语原文，显示开往你那一站的方向。"),
            ("分岔的线路", "线路中途分岔时，只挑出经过你那一站的终点站。"),
            ("第一次坐也不慌", "在哪里买票、怎么过闸机、Direction 和 Sortie 这些站牌用语是什么意思，一步一步讲清楚。"),
            ("机场和景点", "不知道站名也没关系。戴高乐机场、埃菲尔铁塔、卢浮宫，直接按要去的地方来选车站。"),
            ("站名怎么读", "站名下方会附上中文读音。"),
            ("线路和地图", "地铁和 RER 的线路、车站都按线路颜色显示，可以看列表，也可以看地图。"),
            ("没有网络也能用", "线路数据存在 App 里，在地下也能查路线。"),
        ],
        "support_lead": "请先看看常见问题。",
        "faq": [
            ("我该坐哪一趟车？", "选好出发站和到达站，App 会告诉你该坐哪条线，以及站台显示屏上的终点站。RER 的每趟车停靠的车站可能不同，上车前请再看一下站台显示屏上你要下的那一站有没有亮起。"),
            ("“只开到以下车站的列车也可以坐”是什么意思？", "有些列车不开到终点，中途就结束。只要它经过你要下的那一站，就可以坐。App 会把这些终点站一并列出来。"),
            ("时间和实际不一样", "用时是按站间距离估算的。实际的时刻表和运营情况，请以车站的通知为准。"),
            ("能查票价吗？", "暂时还不能。票价计划在之后的更新中加入。"),
            ("施工或运营调整会提醒吗？", "不会。App 不提供实时运营信息。周末和夜间的运营可能有变化，请同时留意车站的通知。"),
            ("没有网络能用吗？", "可以。线路和车站数据都存在 App 里，查路线不需要联网。只有“地图”标签页的底图需要网络。"),
            ("车站或线路有错误", "请在 App 的“关于”标签页里发送反馈，或发邮件告诉我们，我们会在下次更新中改正。"),
        ],
        "privacy_desc": "法国地铁指南不收集个人信息。",
        "privacy_lead": "法国地铁指南没有账号、没有广告，也不做跟踪。不使用位置和相机。",
        "privacy_cards": [
            ("位置和相机", "本 App 不使用位置和相机，也不会请求这些权限。"),
            ("留在设备上的内容", "你最后选择的出发站和到达站，以及最后查看的标签页，会保存在设备上。删除 App 后会一并删除。"),
            ("地图", "“地图”标签页使用 Apple 地图。绘制地图所需的请求适用 Apple 的隐私政策。"),
            ("发送反馈", "你在 App 里发送反馈时，我们会收到你写的内容。只有在你填写时，我们才会收到用于回复的姓名和邮箱，并且只用于回复。"),
            ("政策变更", "本政策如有变更，会先在本页面公布。", "生效日期：2026年12月30日"),
        ],
    },
    "zh-Hant": {
        "dir": "zh-Hant/", "name": "繁體中文", "app": "法國地鐵指南",
        "tagline": "巴黎地鐵，該搭開往哪裡的車？",
        "headline": "巴黎地鐵，照著指標上的終點站搭車",
        "lead": "選好出發站和抵達站，就能知道該搭哪條線，以及指標上寫的是哪個終點站。",
        "sign_eyebrow": "MÉTRO 1", "sign_big": "請搭往 La Défense 方向的列車",
        "icon_alt": "法國地鐵指南 App 圖示", "nav_label": "頁面", "lang_label": "語言",
        "pages": ("首頁", "支援", "隱私權政策"),
        "contact": f"有疑問，或發現車站資訊有誤，請來信 {MAIL}。",
        "credit_title": "資料來源",
        "credit_note": "App 內的路線資料（network.json）擷取自 OpenStreetMap，並以相同的 Open Database License 在" + SOURCE % "公開儲存庫" + "提供下載。",
        "features": [
            ("和指標一模一樣", "巴黎地鐵用終點站的名字標示方向。App 會照指標上的法文原文，顯示開往你那一站的方向。"),
            ("分岔的路線", "路線中途分岔時，只挑出會經過你那一站的終點站。"),
            ("第一次搭也不慌", "在哪裡買票、怎麼過閘門、Direction 和 Sortie 這些指標用語是什麼意思，一步一步說清楚。"),
            ("機場與景點", "不知道站名也沒關係。戴高樂機場、艾菲爾鐵塔、羅浮宮，直接用要去的地方來選車站。"),
            ("站名怎麼唸", "站名下方會附上中文讀音。"),
            ("路線與地圖", "地鐵和 RER 的路線、車站都依路線顏色顯示，可以看列表，也可以看地圖。"),
            ("沒有網路也能用", "路線資料存在 App 裡，在地下也能查路線。"),
        ],
        "support_lead": "請先看看常見問題。",
        "faq": [
            ("我該搭哪一班車？", "選好出發站和抵達站，App 會告訴你該搭哪條線，以及月台顯示器上的終點站。RER 每班車停靠的車站可能不同，上車前請再確認月台顯示器上你要下的那一站有沒有亮起。"),
            ("「只開到這些站的列車也可以搭」是什麼意思？", "有些列車不會開到終點，中途就結束。只要它會經過你要下的那一站，就可以搭。App 會把這些終點站一併列出來。"),
            ("時間和實際不一樣", "乘車時間是依站間距離估算的。實際的時刻表和營運狀況，請以車站的公告為準。"),
            ("可以查票價嗎？", "目前還不行。票價預計在之後的更新中加入。"),
            ("施工或營運異動會通知嗎？", "不會。App 不提供即時營運資訊。週末和夜間的營運可能有變動，請一併留意車站的公告。"),
            ("沒有網路可以用嗎？", "可以。路線和車站資料都存在 App 裡，查路線不需要連線。只有「地圖」分頁的底圖需要網路。"),
            ("車站或路線有錯誤", "請在 App 的「關於」分頁傳送意見，或來信告訴我們，我們會在下次更新修正。"),
        ],
        "privacy_desc": "法國地鐵指南不蒐集個人資料。",
        "privacy_lead": "法國地鐵指南沒有帳號、沒有廣告，也不做追蹤。不使用位置和相機。",
        "privacy_cards": [
            ("位置與相機", "本 App 不使用位置和相機，也不會要求這些權限。"),
            ("留在裝置上的內容", "你最後選擇的出發站和抵達站，以及最後查看的分頁，會保存在裝置上。刪除 App 後會一併刪除。"),
            ("地圖", "「地圖」分頁使用 Apple 地圖。繪製地圖所需的要求適用 Apple 的隱私權政策。"),
            ("傳送意見", "你在 App 裡傳送意見時，我們會收到你寫的內容。只有在你填寫時，我們才會收到用來回覆的姓名和電子郵件，而且只用於回覆。"),
            ("政策變更", "本政策如有變更，會先在本頁面公告。", "生效日期：2026年12月30日"),
        ],
    },
    "es": {
        "dir": "es/", "name": "Español", "app": "France Transit",
        "tagline": "El metro de París, por el destino del cartel",
        "headline": "Sabrás qué metro de París es el tuyo",
        "lead": "Elige dos estaciones y verás qué línea tomar y qué destino aparece en el cartel del andén.",
        "sign_eyebrow": "MÉTRO 1", "sign_big": "Toma el tren en dirección La Défense",
        "icon_alt": "Icono de la app France Transit", "nav_label": "Páginas", "lang_label": "Idioma",
        "pages": ("Inicio", "Ayuda", "Política de privacidad"),
        "contact": f"¿Tienes dudas o has visto un dato incorrecto de una estación? Escribe a {MAIL}.",
        "credit_title": "Fuentes de los datos",
        "credit_note": "Los datos de la red incluidos en la app (network.json) se han extraído de OpenStreetMap y están disponibles bajo la misma Open Database License en el " + SOURCE % "repositorio público" + ".",
        "features": [
            ("Igual que el cartel", "En París, la dirección se indica con el nombre de la última estación de la línea. La app te muestra la dirección que lleva a tu parada, en francés y tal como está escrita en el cartel."),
            ("Líneas con ramales", "Cuando una línea se divide, la app elige solo los destinos del ramal que pasa por tu parada."),
            ("Guía para tu primer viaje", "Dónde comprar el billete, cómo pasar los torniquetes y qué significan palabras de los carteles como Direction y Sortie, paso a paso."),
            ("Aeropuertos y lugares de interés", "No hace falta saber el nombre de la estación. Elige por el lugar al que vas: el aeropuerto Charles de Gaulle, la Torre Eiffel o el Museo del Louvre."),
            ("Líneas y mapa", "Consulta las líneas y estaciones de metro y RER con sus colores, en lista o en el mapa."),
            ("Funciona sin conexión", "Los datos de la red están guardados en la app, así que también funciona bajo tierra."),
        ],
        "support_lead": "Consulta primero las preguntas frecuentes.",
        "faq": [
            ("¿Qué tren tengo que tomar?", "Elige de dónde sales y adónde vas. La app te muestra la línea y el destino que aparece en el cartel del andén. No todos los trenes del RER paran en todas las estaciones, así que comprueba también que tu parada esté iluminada en la pantalla del andén."),
            ("¿Qué significa «También te sirven los trenes que terminan en estas estaciones»?", "Algunos trenes no llegan hasta el final de la línea. Si aun así pasan por tu parada, puedes subir. La app también muestra esos destinos."),
            ("Los tiempos no coinciden con la realidad", "Los tiempos de viaje son estimaciones a partir de la distancia entre estaciones. Para los horarios reales y los cambios de servicio, sigue los avisos de la estación."),
            ("¿Muestra las tarifas?", "Todavía no. Las tarifas están previstas para una actualización posterior."),
            ("¿Avisa de obras o cambios de servicio?", "No. La app no tiene información del servicio en tiempo real. El servicio puede cambiar por la noche y los fines de semana, así que consulta también los avisos de la estación."),
            ("¿Funciona sin conexión?", "Sí. Las líneas y las estaciones están guardadas en la app, así que puedes buscar rutas sin conexión. Solo el mapa de fondo de la pestaña Mapa necesita internet."),
            ("Hay un error en una estación o una línea", "Envíanos un comentario desde la pestaña Información de la app o escríbenos por correo, y lo corregiremos en la próxima actualización."),
        ],
        "privacy_desc": "France Transit no recopila datos personales.",
        "privacy_lead": "France Transit no tiene cuentas, anuncios ni rastreo. No usa tu ubicación ni la cámara.",
        "privacy_cards": [
            ("Ubicación y cámara", "Esta app no usa tu ubicación ni la cámara, y nunca pide esos permisos."),
            ("Lo que se queda en tu dispositivo", "Las últimas estaciones que elegiste y la última pestaña que viste se guardan en tu dispositivo. Al eliminar la app, se borran."),
            ("Mapas", "La pestaña Mapa usa Mapas de Apple. Las solicitudes necesarias para dibujar el mapa se rigen por la política de privacidad de Apple."),
            ("Envío de comentarios", "Cuando envías un comentario desde la app, recibimos lo que has escrito. Tu nombre y tu correo solo se reciben si los indicas, y solo se usan para responderte."),
            ("Cambios", "Si esta política cambia, se actualizará primero esta página.", "En vigor desde el 30 de diciembre de 2026"),
        ],
    },
    "fr": {
        "dir": "fr/", "name": "Français", "app": "France Transit",
        "tagline": "Le métro parisien, par la destination du panneau",
        "headline": "Sachez quel métro prendre à Paris",
        "lead": "Choisissez deux stations : l’app indique la ligne à prendre et la destination inscrite sur le panneau du quai.",
        "sign_eyebrow": "MÉTRO 1", "sign_big": "Prenez la direction La Défense",
        "icon_alt": "Icône de l’app France Transit", "nav_label": "Pages", "lang_label": "Langue",
        "pages": ("Accueil", "Assistance", "Politique de confidentialité"),
        "contact": f"Une question ou une erreur sur une station ? Écrivez à {MAIL}.",
        "credit_title": "Sources des données",
        "credit_note": "Les données du réseau incluses dans l’app (network.json) sont extraites d’OpenStreetMap et disponibles sous la même Open Database License dans le " + SOURCE % "dépôt public" + ".",
        "features": [
            ("Comme sur le panneau", "À Paris, la direction est indiquée par le nom du terminus. L’app affiche la direction qui mène à votre station, telle qu’elle est écrite sur le panneau."),
            ("Lignes à branches", "Quand une ligne se divise, l’app ne retient que les destinations de la branche qui dessert votre station."),
            ("Guide du premier trajet", "Où acheter un billet, comment passer les portiques, ce que veulent dire Direction et Sortie sur les panneaux : tout est expliqué étape par étape."),
            ("Aéroports et lieux à visiter", "Inutile de connaître le nom de la station. Choisissez-la d’après votre destination : l’aéroport Charles-de-Gaulle, la tour Eiffel ou le musée du Louvre."),
            ("Lignes et plan", "Parcourez les lignes et les stations du métro et du RER dans leurs couleurs, en liste ou sur le plan."),
            ("Fonctionne hors ligne", "Les données du réseau sont enregistrées dans l’app : elle fonctionne aussi sous terre."),
        ],
        "support_lead": "Consultez d’abord les questions fréquentes.",
        "faq": [
            ("Quel train dois-je prendre ?", "Choisissez votre station de départ et votre station d’arrivée. L’app indique la ligne à prendre et la destination affichée sur le quai. Les trains du RER ne desservent pas tous les mêmes gares : vérifiez aussi que la vôtre est allumée sur l’écran du quai."),
            ("Que signifie « Les trains dont le terminus est l’une de ces stations conviennent aussi » ?", "Certains trains ne vont pas jusqu’au bout de la ligne. S’ils passent tout de même par votre station, vous pouvez les prendre. L’app affiche aussi ces destinations."),
            ("Les durées ne correspondent pas à la réalité", "Les durées de trajet sont estimées d’après la distance entre les stations. Pour les horaires réels et les perturbations, fiez-vous aux informations affichées en station."),
            ("L’app indique-t-elle les tarifs ?", "Pas encore. Les tarifs sont prévus dans une prochaine mise à jour."),
            ("L’app signale-t-elle les travaux ou les perturbations ?", "Non. L’app ne propose pas d’info trafic en temps réel. Le service peut changer la nuit et le week-end : consultez aussi les informations en station."),
            ("L’app fonctionne-t-elle hors ligne ?", "Oui. Les lignes et les stations sont enregistrées dans l’app, la recherche d’itinéraire fonctionne donc sans connexion. Seul le fond de carte de l’onglet Plan a besoin d’Internet."),
            ("Une station ou une ligne est erronée", "Envoyez-nous un commentaire depuis l’onglet À propos de l’app, ou écrivez-nous par e-mail : ce sera corrigé dans la prochaine mise à jour."),
        ],
        "privacy_desc": "France Transit ne collecte aucune donnée personnelle.",
        "privacy_lead": "France Transit ne comporte ni compte, ni publicité, ni suivi. L’app n’utilise ni votre position ni l’appareil photo.",
        "privacy_cards": [
            ("Position et appareil photo", "Cette app n’utilise ni votre position ni l’appareil photo, et ne demande jamais ces autorisations."),
            ("Ce qui reste sur votre appareil", "Les dernières stations choisies et le dernier onglet consulté restent sur votre appareil. Ils sont effacés quand vous supprimez l’app."),
            ("Plans", "L’onglet Plan utilise Plans d’Apple. Les requêtes nécessaires à l’affichage de la carte relèvent de la politique de confidentialité d’Apple."),
            ("Envoi de commentaires", "Quand vous envoyez un commentaire depuis l’app, nous recevons ce que vous avez écrit. Un nom et une adresse e-mail ne sont reçus que si vous les indiquez, et ne servent qu’à vous répondre."),
            ("Modifications", "Si cette politique change, cette page sera mise à jour en premier.", "En vigueur depuis le 30 décembre 2026"),
        ],
    },
    "de": {
        "dir": "de/", "name": "Deutsch", "app": "France Transit",
        "tagline": "Pariser Metro: nach dem Ziel auf dem Schild",
        "headline": "Wissen, welche Pariser Metro die richtige ist",
        "lead": "Wähle zwei Stationen und sieh, welche Linie du nimmst und welches Ziel auf dem Schild am Bahnsteig steht.",
        "sign_eyebrow": "MÉTRO 1", "sign_big": "Nimm den Zug Richtung La Défense",
        "icon_alt": "App-Symbol von France Transit", "nav_label": "Seiten", "lang_label": "Sprache",
        "pages": ("Start", "Hilfe", "Datenschutzerklärung"),
        "contact": f"Fragen oder eine falsche Angabe zu einer Station? Schreib an {MAIL}.",
        "credit_title": "Datenquellen",
        "credit_note": "Die Netzdaten in der App (network.json) stammen aus OpenStreetMap und stehen unter derselben Open Database License im " + SOURCE % "öffentlichen Repository" + " bereit.",
        "features": [
            ("Wie auf dem Schild", "In Paris steht als Richtung der Name der Endstation. Die App zeigt dir die Richtung zu deiner Station, auf Französisch und genau so, wie sie auf dem Schild steht."),
            ("Linien mit Ästen", "Wo sich eine Linie teilt, zeigt die App nur die Ziele auf deinem Ast."),
            ("Tipps für die erste Fahrt", "Wo du Tickets kaufst, wie du durch die Sperre kommst und was Wörter wie Direction und Sortie auf den Schildern bedeuten, Schritt für Schritt erklärt."),
            ("Flughäfen und Sehenswürdigkeiten", "Du musst den Stationsnamen nicht kennen. Wähle einfach dein Ziel: den Flughafen Charles de Gaulle, den Eiffelturm oder den Louvre."),
            ("Linien und Karte", "Sieh dir die Linien und Stationen von Metro und RER in ihren Linienfarben an, als Liste oder auf der Karte."),
            ("Funktioniert offline", "Die Netzdaten sind in der App gespeichert, sie funktioniert also auch unter der Erde."),
        ],
        "support_lead": "Sieh dir zuerst die häufigen Fragen an.",
        "faq": [
            ("Welchen Zug soll ich nehmen?", "Wähle Start und Ziel. Die App zeigt dir die Linie und das Fahrtziel, das am Bahnsteig angezeigt wird. RER-Züge halten nicht alle an jeder Station. Achte deshalb auch darauf, dass deine Station auf der Anzeige am Bahnsteig leuchtet."),
            ("Was bedeutet „Züge, die an diesen Stationen enden, passen auch“?", "Manche Züge fahren nicht bis zum Ende der Linie. Wenn sie trotzdem an deiner Station halten, kannst du einsteigen. Die App zeigt auch diese Ziele an."),
            ("Die Zeiten stimmen nicht mit der Wirklichkeit überein", "Die Fahrzeiten sind Schätzungen nach der Entfernung zwischen den Stationen. Für echte Fahrpläne und Änderungen im Betrieb gelten die Hinweise in der Station."),
            ("Zeigt die App Fahrpreise an?", "Noch nicht. Fahrpreise sind für ein späteres Update geplant."),
            ("Kennt die App Sperrungen oder Änderungen im Betrieb?", "Nein. Die App hat keine Live-Informationen zum Betrieb. Nachts und am Wochenende kann sich der Betrieb ändern, achte deshalb auch auf die Hinweise in der Station."),
            ("Funktioniert die App offline?", "Ja. Linien und Stationen sind in der App gespeichert, die Routensuche funktioniert also ohne Verbindung. Nur die Hintergrundkarte im Tab Karte braucht Internet."),
            ("Eine Station oder Linie ist falsch", "Sende uns Feedback über den Tab Info in der App oder schreib uns eine E-Mail. Wir korrigieren es mit dem nächsten Update."),
        ],
        "privacy_desc": "France Transit erhebt keine personenbezogenen Daten.",
        "privacy_lead": "France Transit kommt ohne Konto, ohne Werbung und ohne Tracking aus. Die App nutzt weder deinen Standort noch die Kamera.",
        "privacy_cards": [
            ("Standort und Kamera", "Diese App nutzt weder deinen Standort noch die Kamera und fragt nie nach diesen Berechtigungen."),
            ("Was auf deinem Gerät bleibt", "Die zuletzt gewählten Stationen und der zuletzt geöffnete Tab bleiben auf deinem Gerät. Wenn du die App löschst, werden sie entfernt."),
            ("Karten", "Der Tab Karte nutzt Apple Karten. Für Anfragen, die zum Zeichnen der Karte nötig sind, gilt die Datenschutzrichtlinie von Apple."),
            ("Feedback senden", "Wenn du Feedback aus der App sendest, erhalten wir deinen Text. Name und E-Mail-Adresse erhalten wir nur, wenn du sie angibst, und nutzen sie nur für die Antwort."),
            ("Änderungen", "Wenn sich diese Erklärung ändert, wird zuerst diese Seite aktualisiert.", "Gültig ab: 30. Dezember 2026"),
        ],
    },
}

NAMES = ("index.html", "support.html", "privacy.html")


def url(lang, name):
    return BASE + TEXT[lang]["dir"] + ("" if name == "index.html" else name)


def page(lang, name, title, description, body):
    T = TEXT[lang]
    up = "../" if T["dir"] else ""
    labels = dict(zip(NAMES, T["pages"]))
    nav = "\n".join(
        f'    <a href="{n}"' + (' aria-current="page"' if n == name else "") + f">{label}</a>"
        for n, label in labels.items()
    )
    alternates = "\n".join(f'<link rel="alternate" hreflang="{code}" href="{url(code, name)}">' for code in TEXT)
    switch = " · ".join(
        f'<a href="{up}{TEXT[code]["dir"]}{name}" hreflang="{code}" lang="{code}"'
        + (' aria-current="page"' if code == lang else "") + f'>{TEXT[code]["name"]}</a>'
        for code in TEXT
    )
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="light dark">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{url(lang, name)}">
{alternates}
<link rel="stylesheet" href="{up}style.css">
<link rel="icon" href="{up}icon.png">
<link rel="apple-touch-icon" href="{up}icon.png">
</head>
<body>
<div class="container">

  <header class="site">
    <img src="{up}icon.png" alt="{T["icon_alt"]}">
    <div>
      <div class="title">{T["app"]}</div>
      <div class="subtitle">{T["tagline"]}</div>
    </div>
  </header>

  <nav class="pages" aria-label="{T["nav_label"]}">
{nav}
  </nav>

  <main>
{body}
    <div class="contact">
      {T["contact"]}
    </div>
  </main>

  <footer class="site">
    © 2026 Leeo · <a href="support.html">{labels["support.html"]}</a> · <a href="privacy.html">{labels["privacy.html"]}</a>
    <nav aria-label="{T["lang_label"]}">{switch}</nav>
  </footer>
</div>
</body>
</html>
"""


def card(title, *paras):
    return '    <div class="card">\n      <h3>' + title + "</h3>\n" + "".join(f"      <p>{p}</p>\n" for p in paras) + "    </div>\n"


def home(T):
    out = f'    <h1>{T["headline"]}</h1>\n    <p class="lead">{T["lead"]}</p>\n'
    out += f'    <div class="sign"><div class="eyebrow">{T["sign_eyebrow"]}</div><div class="big">{T["sign_big"]}</div></div>\n'
    for t, p in T["features"]:
        out += card(t, p)
    out += f'    <h2>{T["credit_title"]}</h2>\n    <div class="card"><p>{CREDIT} {T["credit_note"]}</p></div>\n'
    return out


def support(T):
    out = f'    <h1>{T["pages"][1]}</h1>\n    <p class="lead">{T["support_lead"]}</p>\n'
    for t, p in T["faq"]:
        out += card(t, p)
    return out


def privacy(lang, T):
    kit = (Path(__file__).resolve().parent / f"privacy-kit.{lang}.html").read_text(encoding="utf-8")
    out = f'    <h1>{T["pages"][2]}</h1>\n    <p class="lead">{T["privacy_lead"]}</p>\n'
    out += f'    <div class="card">{kit}</div>\n'
    for c in T["privacy_cards"]:
        out += card(*c)
    return out


def main():
    sep = " · "
    for lang, T in TEXT.items():
        d = DOCS / T["dir"]
        d.mkdir(parents=True, exist_ok=True)
        _, support_name, privacy_name = T["pages"]
        (d / "index.html").write_text(page(lang, "index.html", T["app"] + sep + T["tagline"], T["lead"], home(T)), encoding="utf-8")
        (d / "support.html").write_text(page(lang, "support.html", support_name + sep + T["app"], T["lead"], support(T)), encoding="utf-8")
        (d / "privacy.html").write_text(page(lang, "privacy.html", privacy_name + sep + T["app"], T["privacy_desc"], privacy(lang, T)), encoding="utf-8")
    print("docs 를 만들었습니다:", DOCS)


if __name__ == "__main__":
    main()
