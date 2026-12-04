import streamlit as st

st.set_page_config(page_title="My Calculator", page_icon="🧮", layout="wide")

# ---------------- css to make it pink and big ----------------
st.markdown(
    """
<style>
.stApp {
    background: linear-gradient(135deg, #ffe3ef 0%, #ffc4dc 50%, #ffb0d0 100%);
}
header, footer, #MainMenu, [data-testid="stToolbar"] {display: none !important;}
.block-container {max-width: 80vw !important; padding: 5vh 0 0 0 !important; margin: 0 auto;}

/* stop buttons going faded when clicked */
[data-stale="true"] {opacity: 1 !important; transition: none !important;}

/* the calculator box */
.st-key-calc {
    background: #fff0f6;
    border: 2px solid #ff9cc6;
    border-radius: 28px;
    padding: 2.2vh 1.6vw !important;
    box-shadow: 0 25px 60px rgba(214, 51, 132, 0.35);
    gap: 1.2vh !important;
}
.st-key-calc [data-testid="stHorizontalBlock"] {gap: 1vw !important; flex-wrap: nowrap !important;}
.st-key-calc [data-testid="stColumn"] {min-width: 0 !important; flex: 1 1 0 !important; width: auto !important;}

/* the screen */
.screen {
    background: linear-gradient(145deg, #ffffff, #ffe6f1);
    border: 2px solid #ffc2dc;
    border-radius: 20px;
    padding: 1.5vh 2vw;
    text-align: right;
    height: 17vh;
    display: flex;
    flex-direction: column;
    justify-content: flex-end;
}
.top-text {color: #c2588c; font-size: 2.6vh; min-height: 3.2vh;}
.big-text {color: #5a0f35; font-weight: 700; line-height: 1.1; overflow: hidden; white-space: nowrap;}

/* all buttons */
.st-key-calc button {
    height: 13vh;
    min-height: 56px;
    border-radius: 18px;
    border: none;
    background: #ffd3e6;
    color: #5a0f35;
    box-shadow: 0 5px 0 #f5a3c7;
}
.st-key-calc button p {font-size: 4.5vh; font-weight: 700;}
.st-key-calc button:hover {background: #ffc0dc; color: #5a0f35;}
.st-key-calc button:active {transform: translateY(4px); box-shadow: 0 1px 0 #f5a3c7;}
.st-key-calc button:focus:not(:active) {color: #5a0f35; border: none;}
.st-key-calc button [aria-label^="Shortcut"] {display: none;}

/* + - x / buttons */
div[class*="st-key-op_"] button {background: #ff8fc0; color: white; box-shadow: 0 5px 0 #e0609a;}
div[class*="st-key-op_"] button:hover {background: #ff7ab4; color: white;}
div[class*="st-key-op_"] button:focus:not(:active) {color: white;}

/* backspace button */
.st-key-back button {background: #ffe9f2; color: #d63384;}
.st-key-back button:hover {background: #ffdbe9; color: #d63384;}
.st-key-back button:focus:not(:active) {color: #d63384;}

/* equals button */
.st-key-equals button {background: linear-gradient(135deg, #ff4f9a, #d63384); color: white; box-shadow: 0 5px 0 #a8215f;}
.st-key-equals button:hover {background: linear-gradient(135deg, #ff66a8, #e0418f); color: white;}
.st-key-equals button:focus:not(:active) {color: white;}

/* hidden buttons that are only there for extra keyboard keys */
.st-key-hidden {display: none !important;}
</style>
""",
    unsafe_allow_html=True,
)

# ---------------- saving stuff so it doesnt reset every click ----------------
if "screen" not in st.session_state:
    st.session_state.screen = "0"
if "top_text" not in st.session_state:
    st.session_state.top_text = ""
if "first_number" not in st.session_state:
    st.session_state.first_number = None
if "operator" not in st.session_state:
    st.session_state.operator = None
if "new_number" not in st.session_state:
    st.session_state.new_number = False
if "just_did_equals" not in st.session_state:
    st.session_state.just_did_equals = False


# ---------------- functions ----------------
def clear_everything():
    st.session_state.screen = "0"
    st.session_state.top_text = ""
    st.session_state.first_number = None
    st.session_state.operator = None
    st.session_state.new_number = False
    st.session_state.just_did_equals = False


def make_nice(number):
    # this removes the .0 from numbers like 5.0
    if number == int(number):
        return str(int(number))
    return str(round(number, 10))


def do_math(a, op, b):
    if op == "+":
        return a + b
    if op == "−":
        return a - b
    if op == "×":
        return a * b
    if op == "÷":
        return a / b


def press_number(n):
    # if there was an error or we just did = then start fresh
    if st.session_state.screen == "Error" or st.session_state.just_did_equals:
        clear_everything()

    if st.session_state.new_number or st.session_state.screen == "0":
        st.session_state.screen = n
        st.session_state.new_number = False
    elif len(st.session_state.screen) < 15:
        st.session_state.screen = st.session_state.screen + n


def press_operator(op):
    if st.session_state.screen == "Error":
        return

    # if theres already a sum waiting do it first (like 2 + 3 + ...)
    if st.session_state.operator is not None and st.session_state.new_number == False:
        try:
            answer = do_math(st.session_state.first_number, st.session_state.operator,
                             float(st.session_state.screen))
            st.session_state.screen = make_nice(answer)
        except (ZeroDivisionError, OverflowError):
            clear_everything()
            st.session_state.screen = "Error"
            return

    st.session_state.first_number = float(st.session_state.screen)
    st.session_state.operator = op
    st.session_state.top_text = st.session_state.screen + " " + op
    st.session_state.new_number = True
    st.session_state.just_did_equals = False


def press_equals():
    if st.session_state.operator is None or st.session_state.screen == "Error":
        return

    first = st.session_state.first_number
    op = st.session_state.operator
    second = float(st.session_state.screen)

    st.session_state.top_text = make_nice(first) + " " + op + " " + st.session_state.screen + " ="
    try:
        st.session_state.screen = make_nice(do_math(first, op, second))
    except (ZeroDivisionError, OverflowError):
        st.session_state.screen = "Error"

    st.session_state.first_number = None
    st.session_state.operator = None
    st.session_state.new_number = True
    st.session_state.just_did_equals = True


def press_backspace():
    # after an answer or error, backspace clears the whole thing
    if st.session_state.screen == "Error" or st.session_state.just_did_equals:
        clear_everything()
    # if you just pressed an operator, backspace removes it
    elif st.session_state.new_number and st.session_state.operator is not None:
        st.session_state.operator = None
        st.session_state.top_text = ""
        st.session_state.new_number = False
    else:
        st.session_state.screen = st.session_state.screen[:-1]
        if st.session_state.screen == "" or st.session_state.screen == "-":
            st.session_state.screen = "0"


# ---------------- the calculator ----------------
with st.container(key="calc"):
    # make the text smaller if the number is long
    text_size = "9vh"
    if len(st.session_state.screen) > 12:
        text_size = "6vh"

    st.markdown(
        f"""
        <div class="screen">
            <div class="top-text">{st.session_state.top_text}&nbsp;</div>
            <div class="big-text" style="font-size: {text_size};">{st.session_state.screen}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # shortcut = the keyboard key that presses the button
    row1 = st.columns(4)
    row1[0].button("7", key="num7", on_click=press_number, args=("7",), shortcut="7", width="stretch")
    row1[1].button("8", key="num8", on_click=press_number, args=("8",), shortcut="8", width="stretch")
    row1[2].button("9", key="num9", on_click=press_number, args=("9",), shortcut="9", width="stretch")
    row1[3].button("÷", key="op_divide", on_click=press_operator, args=("÷",), shortcut="D", width="stretch")

    row2 = st.columns(4)
    row2[0].button("4", key="num4", on_click=press_number, args=("4",), shortcut="4", width="stretch")
    row2[1].button("5", key="num5", on_click=press_number, args=("5",), shortcut="5", width="stretch")
    row2[2].button("6", key="num6", on_click=press_number, args=("6",), shortcut="6", width="stretch")
    row2[3].button("×", key="op_times", on_click=press_operator, args=("×",), shortcut="Shift+8", width="stretch")

    row3 = st.columns(4)
    row3[0].button("1", key="num1", on_click=press_number, args=("1",), shortcut="1", width="stretch")
    row3[1].button("2", key="num2", on_click=press_number, args=("2",), shortcut="2", width="stretch")
    row3[2].button("3", key="num3", on_click=press_number, args=("3",), shortcut="3", width="stretch")
    row3[3].button("−", key="op_minus", on_click=press_operator, args=("−",), shortcut="M", width="stretch")

    row4 = st.columns(4)
    row4[0].button("⌫", key="back", on_click=press_backspace, shortcut="Backspace", width="stretch")
    row4[1].button("0", key="num0", on_click=press_number, args=("0",), shortcut="0", width="stretch")
    row4[2].button("=", key="equals", on_click=press_equals, shortcut="Enter", width="stretch")
    row4[3].button("+", key="op_plus", on_click=press_operator, args=("+",), shortcut="P", width="stretch")

# extra keyboard keys (these buttons are hidden with css)
with st.container(key="hidden"):
    st.button("×", key="x_key", on_click=press_operator, args=("×",), shortcut="X")
    st.button("+", key="a_key", on_click=press_operator, args=("+",), shortcut="A")
    st.button("−", key="s_key", on_click=press_operator, args=("−",), shortcut="S")
