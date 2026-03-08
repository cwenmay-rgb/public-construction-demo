
import streamlit as st

st.set_page_config(
    page_title="離不開的工程會議室",
    page_icon="🔐",
    layout="wide",
)

PUZZLES = [
    {
        "id": "invite",
        "name": "桌上邀請函",
        "title": "開工前的高規格餐敘",
        "scene": "你在會議桌上看到一張邀請函：『今晚 8 點，先到高級餐廳聊聊後續合作，很多事情比較好談。』",
        "question": "面對與機關往來對象的這類邀約，較適當的處理方式是？",
        "options": [
            "接受邀約，先建立關係，反正還沒談到具體利益。",
            "婉拒私人高規格餐敘，改以正式會議或公開方式討論。",
            "改約一般便餐即可，應該就沒有問題。",
        ],
        "correct": 1,
        "feedback": [
            "即使未明講對價，高規格招待仍可能造成不當往來或觀感疑慮。",
            "把互動拉回正式、公開、可留痕的場域，是較穩妥的廉能作法。",
            "雖然風險較低，但時機、關係與互動目的仍可能引發廉政疑慮。",
        ],
        "principle": "合作可以正常進行，但公私界線要清楚。",
        "code": "4",
    },
    {
        "id": "whiteboard",
        "name": "白板流程圖",
        "title": "設計變更的私下默契",
        "scene": "白板上寫著流程：『先和熟識窗口講好方向 → 之後補文件 → 會議紀錄可簡化』。",
        "question": "這組流程中，最核心的不妥之處是？",
        "options": [
            "先形成私下默契，再回頭補正式程序。",
            "白板字寫得不夠清楚，容易誤解。",
            "流程太有效率，正式文件可能跟不上。",
        ],
        "correct": 0,
        "feedback": [
            "工程變更應有專業依據與正式程序，不宜先私下協調、後補文件。",
            "這不是關鍵。真正的問題是程序被私下默契取代。",
            "效率不是問題核心，程序正當性與可稽核性才是重點。",
        ],
        "principle": "工程決策應建立在專業、書面依據與完整留痕。",
        "code": "1",
    },
    {
        "id": "phone",
        "name": "手機訊息",
        "title": "驗收前的內部意見",
        "scene": "手機跳出訊息：『驗收前內部檢查意見先傳我，我們好先修，這樣大家都省時間。』",
        "question": "較適當的處理方式是？",
        "options": [
            "直接先傳給熟識窗口，反正只是為了提高效率。",
            "先口頭透露重點，不留下紀錄即可。",
            "先確認資訊屬性與提供依據，必要時循正式程序統一處理。",
        ],
        "correct": 2,
        "feedback": [
            "未經授權提前提供內部資訊，可能影響公平性與資訊控管。",
            "刻意不留紀錄反而是警訊，口頭揭露同樣可能造成風險。",
            "效率重要，但資訊提供仍須兼顧授權、程序與公平。",
        ],
        "principle": "不能為了省時而犧牲程序公平與資訊控管。",
        "code": "7",
    },
    {
        "id": "monitor",
        "name": "電腦螢幕",
        "title": "熟識建築師的請託",
        "scene": "電腦畫面停留在聊天視窗：『這案子幫我跟承辦講一下，未來有機會我們也會互相照應。』",
        "question": "面對這類人情壓力，較適當的做法是？",
        "options": [
            "基於交情先幫忙試探承辦態度。",
            "明確表示案件應依規定審查，不代為關說，建議循正式管道。",
            "不直接答應，但私下提醒承辦多注意這件案子。",
        ],
        "correct": 1,
        "feedback": [
            "以私人關係介入公務判斷，容易形成不當關說疑慮。",
            "把互動導回制度與程序，是維持合作與廉潔界線的穩健作法。",
            "即使未明講結論，仍可能對承辦形成壓力，影響獨立判斷。",
        ],
        "principle": "人情不能凌駕制度，案件應回歸公開平等的程序。",
        "code": "3",
    },
    {
        "id": "drawer",
        "name": "抽屜文件夾",
        "title": "履約數據異常",
        "scene": "你在抽屜裡找到一份履約文件，發現關鍵數據異常。若提出，可能拖延進度；若不提，短期內大家都比較省事。",
        "question": "這時較適當的處理方式是？",
        "options": [
            "先不提，等真的出問題再說。",
            "依內控與契約管理機制提出，保留事證並正式處理。",
            "先私下問對方能否自行修正，不必讓機關知道。",
        ],
        "correct": 1,
        "feedback": [
            "延後揭露異常只會擴大風險，後續責任也可能更重。",
            "及早揭露、依法處理與完整留痕，才是真正保護組織與個人的方式。",
            "若已涉及實質履約內容，僅私下處理可能造成控管失靈。",
        ],
        "principle": "穩定合作不是掩蓋問題，而是及時揭露並依制度處理。",
        "code": "9",
    },
]

FINAL_CODE = "".join(p["code"] for p in PUZZLES)

def init_state():
    defaults = {
        "started": False,
        "solved": {},
        "current_puzzle": None,
        "door_unlocked": False,
        "unlock_message": "",
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

def reset_game():
    for key in ["started", "solved", "current_puzzle", "door_unlocked", "unlock_message", "entered_code"]:
        if key in st.session_state:
            del st.session_state[key]
    init_state()

def render_sidebar():
    st.sidebar.title("🔐 通關面板")
    solved_codes = [p["code"] for p in PUZZLES if st.session_state["solved"].get(p["id"], False)]

    st.sidebar.write(f"**已解開：** {len(solved_codes)} / {len(PUZZLES)}")

    if solved_codes:
        st.sidebar.write("**已取得密碼：** " + " - ".join(solved_codes))
    else:
        st.sidebar.write("**已取得密碼：** 尚無")

    st.sidebar.divider()
    entered_code = st.sidebar.text_input("請輸入 5 位數密碼", max_chars=5, key="entered_code")

    if st.sidebar.button("嘗試解鎖", use_container_width=True):
        if entered_code == FINAL_CODE:
            st.session_state["door_unlocked"] = True
            st.session_state["unlock_message"] = "門鎖解除成功，你已完成廉能決策驗證。"
        else:
            st.session_state["unlock_message"] = "密碼不正確，請重新檢查各物件取得的線索。"

    if st.session_state["unlock_message"]:
        st.sidebar.info(st.session_state["unlock_message"])

    st.sidebar.divider()
    if st.sidebar.button("重新開始", use_container_width=True):
        reset_game()
        st.rerun()

def render_intro():
    st.title("離不開的工程會議室")
    st.caption("工程 × 廉能論壇｜密室逃脫式互動原型")

    st.markdown(
        """
會議結束後，門禁系統突然鎖定。  
螢幕顯示：

> **請完成廉能決策驗證，恢復離場權限。**

你必須觀察房間中的文件、訊息與設備，做出正確判斷，才能輸入密碼離開房間。
"""
    )

    c1, c2, c3 = st.columns(3)
    with c1:
        st.info("成熟情境：以工程履約、設計變更、驗收與請託風險為核心。")
    with c2:
        st.info("解謎玩法：點擊物件、答題、取得密碼、解鎖出口。")
    with c3:
        st.info("論壇適用：手機、平板、桌機都能玩，適合活動現場。")

    if st.button("進入會議室", type="primary", use_container_width=True):
        st.session_state["started"] = True
        st.rerun()

def render_room():
    st.title("會議室場景")
    st.progress(len(st.session_state["solved"]) / len(PUZZLES))

    st.markdown("請點擊下列物件進行調查：")

    col1, col2 = st.columns(2)
    with col1:
        for puzzle in PUZZLES[:3]:
            solved_mark = "✅" if st.session_state["solved"].get(puzzle["id"], False) else "📄"
            if st.button(f"{solved_mark} {puzzle['name']}", key=f"btn_{puzzle['id']}", use_container_width=True):
                st.session_state["current_puzzle"] = puzzle["id"]
                st.rerun()

    with col2:
        for puzzle in PUZZLES[3:]:
            solved_mark = "✅" if st.session_state["solved"].get(puzzle["id"], False) else "📄"
            if st.button(f"{solved_mark} {puzzle['name']}", key=f"btn_{puzzle['id']}", use_container_width=True):
                st.session_state["current_puzzle"] = puzzle["id"]
                st.rerun()

    st.divider()
    st.write("### 場景提示")
    st.write("- 桌上有一封邀請函")
    st.write("- 白板上留有流程便條")
    st.write("- 手機有未讀訊息")
    st.write("- 電腦畫面停留在聊天視窗")
    st.write("- 抽屜裡有履約文件")

    if len(st.session_state["solved"]) == len(PUZZLES):
        st.success("你已取得全部密碼，請到左側輸入門鎖密碼。")

def render_puzzle():
    puzzle_id = st.session_state["current_puzzle"]
    puzzle = next(p for p in PUZZLES if p["id"] == puzzle_id)

    st.title(puzzle["title"])
    st.caption(puzzle["name"])

    st.write("### 情境")
    st.info(puzzle["scene"])

    if st.session_state["solved"].get(puzzle["id"], False):
        st.success(f"這題已解開，你取得的線索是：{puzzle['code']}")
        st.write(f"**原則提醒：** {puzzle['principle']}")
        if st.button("返回房間", use_container_width=True):
            st.session_state["current_puzzle"] = None
            st.rerun()
        return

    st.write("### 題目")
    st.write(puzzle["question"])

    answer = st.radio(
        "請選擇一項",
        options=range(len(puzzle["options"])),
        format_func=lambda i: puzzle["options"][i],
        key=f"radio_{puzzle['id']}",
    )

    if st.button("提交答案", type="primary", use_container_width=True):
        if answer == puzzle["correct"]:
            st.session_state["solved"][puzzle["id"]] = True
            st.success("答對了。")
            st.success(f"你取得線索：{puzzle['code']}")
            st.write(puzzle["feedback"][answer])
            st.write(f"**原則提醒：** {puzzle['principle']}")
        else:
            st.error("這題尚未解開。")
            st.write(puzzle["feedback"][answer])
            st.write(f"**原則提醒：** {puzzle['principle']}")

    if st.button("返回房間", use_container_width=True):
        st.session_state["current_puzzle"] = None
        st.rerun()

def render_success():
    st.title("🎉 成功離開房間")
    st.success("你已完成全部廉能決策驗證。")

    st.markdown(
        """
你順利辨識了以下風險情境：
- 高規格招待
- 私下默契與補程序
- 驗收前內部資訊提供
- 人情請託與關說風險
- 履約異常是否揭露

**核心訊息：**  
真正穩固的工程合作，不是靠模糊地帶維持，而是建立在公開、專業、程序與信任之上。
"""
    )

    if st.button("再玩一次", type="primary", use_container_width=True):
        reset_game()
        st.rerun()

def main():
    init_state()
    render_sidebar()

    if st.session_state["door_unlocked"]:
        render_success()
    elif not st.session_state["started"]:
        render_intro()
    elif st.session_state["current_puzzle"] is None:
        render_room()
    else:
        render_puzzle()

if __name__ == "__main__":
    main()
