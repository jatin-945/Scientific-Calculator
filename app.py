import streamlit as st
import math
import re

st.set_page_config(page_title="Scientific Calculator", page_icon="🧮")

# ── Session state init ──────────────────────────────────────────────────────
for key, default in [("expr", ""), ("history", [])]:
    if key not in st.session_state:
        st.session_state[key] = default

# ── Helper functions ────────────────────────────────────────────────────────
def add(val):
    st.session_state.expr += str(val)

def clear():
    st.session_state.expr = ""

def backspace():
    st.session_state.expr = st.session_state.expr[:-1]

def calculate():
    try:
        expression = st.session_state.expr
        if not expression:
            return

        # Safe replacements
        expression = expression.replace("π", str(math.pi))
        # Replace standalone 'e' (not part of scientific notation like 1e10)
        expression = re.sub(r'(?<![0-9])e(?![0-9])', str(math.e), expression)
        expression = expression.replace("^", "**")
        expression = expression.replace("%", "/100")

        result = eval(expression, {"__builtins__": None}, {
            "sin": math.sin,
            "cos": math.cos,
            "tan": math.tan,
            "log": math.log10,
            "ln": math.log,
            "sqrt": math.sqrt,
            "fact": math.factorial,
            "abs": abs,
        })

        # Round to avoid floating-point noise (e.g. 0.1+0.2)
        if isinstance(result, float):
            result = round(result, 10)

        # Save to history
        history_entry = f"{st.session_state.expr}  =  {result}"
        st.session_state.history.insert(0, history_entry)
        if len(st.session_state.history) > 10:
            st.session_state.history.pop()

        st.session_state.expr = str(result)
    except Exception:
        st.session_state.expr = "Error"

def clear_history():
    st.session_state.history = []

# ── Styling ─────────────────────────────────────────────────────────────────
st.markdown("""
<style>
    div.stButton > button {
        width: 100%;
        height: 48px;
        font-size: 16px;
        border-radius: 8px;
    }
    div.stTextInput > div > input {
        font-size: 22px;
        text-align: right;
        background-color: #1e1e2e;
        color: #cdd6f4;
        border-radius: 8px;
        padding: 10px 14px;
    }
</style>
""", unsafe_allow_html=True)

# ── Title & Display ──────────────────────────────────────────────────────────
st.title("🧮 Scientific Calculator")

st.text_input("Display", value=st.session_state.expr, disabled=True, label_visibility="collapsed")

# ── Action Row: Clear / Backspace / % / ÷ ───────────────────────────────────
a1, a2, a3, a4 = st.columns(4)
with a1:
    st.button("AC", on_click=clear, help="Clear all")
with a2:
    st.button("⌫", on_click=backspace, help="Delete last character")
with a3:
    st.button("%", on_click=add, args=("%",))
with a4:
    st.button("÷", on_click=add, args=("/",))

# ── Number Pad ───────────────────────────────────────────────────────────────
r1c1, r1c2, r1c3, r1c4 = st.columns(4)
with r1c1: st.button("7", on_click=add, args=("7",))
with r1c2: st.button("8", on_click=add, args=("8",))
with r1c3: st.button("9", on_click=add, args=("9",))
with r1c4: st.button("×", on_click=add, args=("*",))

r2c1, r2c2, r2c3, r2c4 = st.columns(4)
with r2c1: st.button("4", on_click=add, args=("4",))
with r2c2: st.button("5", on_click=add, args=("5",))
with r2c3: st.button("6", on_click=add, args=("6",))
with r2c4: st.button("−", on_click=add, args=("-",))

r3c1, r3c2, r3c3, r3c4 = st.columns(4)
with r3c1: st.button("1", on_click=add, args=("1",))
with r3c2: st.button("2", on_click=add, args=("2",))
with r3c3: st.button("3", on_click=add, args=("3",))
with r3c4: st.button("+", on_click=add, args=("+",))

r4c1, r4c2, r4c3, r4c4 = st.columns(4)
with r4c1: st.button("(", on_click=add, args=("(",))
with r4c2: st.button("0", on_click=add, args=("0",))
with r4c3: st.button(".", on_click=add, args=(".",))
with r4c4: st.button("=", on_click=calculate)

# ── Scientific Functions ─────────────────────────────────────────────────────
st.markdown("---")
st.markdown("**Scientific**")

s1, s2, s3, s4 = st.columns(4)
with s1:
    st.button("sin", on_click=add, args=("sin(",))
    st.button("cos", on_click=add, args=("cos(",))
with s2:
    st.button("tan", on_click=add, args=("tan(",))
    st.button("log", on_click=add, args=("log(",))
with s3:
    st.button("ln", on_click=add, args=("ln(",))
    st.button("√", on_click=add, args=("sqrt(",))
with s4:
    st.button("π", on_click=add, args=("π",))
    st.button("e", on_click=add, args=("e",))

# ── Advanced Functions ───────────────────────────────────────────────────────
st.markdown("**Advanced**")

v1, v2, v3, v4 = st.columns(4)
with v1:
    st.button("^", on_click=add, args=("^",))
    st.button("x²", on_click=add, args=("**2",))
with v2:
    st.button("x³", on_click=add, args=("**3",))
    st.button("1/x", on_click=add, args=("1/(",))
with v3:
    st.button("fact", on_click=add, args=("fact(",))
    st.button("abs", on_click=add, args=("abs(",))
with v4:
    st.button(")", on_click=add, args=(")",))
    st.button("EXP", on_click=add, args=("e",), help="Euler's number (2.718...)")

# ── History ──────────────────────────────────────────────────────────────────
if st.session_state.history:
    st.markdown("---")
    col_hist, col_clr = st.columns([4, 1])
    with col_hist:
        st.markdown("**Recent Calculations**")
    with col_clr:
        st.button("Clear History", on_click=clear_history)
    for entry in st.session_state.history:
        st.code(entry, language=None)
