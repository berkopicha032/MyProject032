import streamlit as st
import pandas as pd

# 1. Заглавие на приложението
st.title("📊 Любими неща – класна анкета")

# 2. Запомняне на данни (session_state)
# Проверяваме дали вече имаме създаден речник с цветове в паметта.
# Ако нямаме, го създаваме с начални стойности 0.
if "colors" not in st.session_state:
    st.session_state.colors = {
        "Червен": 0,
        "Син": 0,
        "Зелен": 0,
        "Жълт": 0
    }

# 3. Вход от потребителя
# Създаваме падащо меню, като взимаме ключовете (имената на цветовете) от речника
color = st.selectbox("Избери своя любим цвят:", list(st.session_state.colors.keys()))

# 4. Бутон и логика
# Когато бутонът се натисне, увеличаваме брояча за избрания цвят
if st.button("Запази избора"):
    st.session_state.colors[color] += 1
    st.success(f"Твоят глас за {color} беше отчетен!")

# 5. От данни към графика
# Превръщаме речника в таблица (DataFrame), за да може Streamlit да я разчете лесно
colors_df = pd.DataFrame.from_dict(
    st.session_state.colors,
    orient="index",
    columns=["Брой гласове"]
)

# 6. Показване на графиката
st.write("### Текущи резултати:")
st.bar_chart(colors_df)
