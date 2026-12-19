import streamlit as st
from bijli_logic import *

st.title("Bijli Bill Calculator")

units = 0
for name, watts in APPLIANCES.items():
    hours = st.slider(f"{name} hours per day", 0, 24, 5)
    units += monthly_units(watts, hours)

bill = total_bill(units)
c1, c2 = st.columns(2)
c1.metric("Units this month", units)
c2.metric("Total bill", f"Rs {bill['total']}")

st.subheader(usage_level(units))
rows = [r for r in breakdown(units) if r[1] > 0]
st.table({"Rate": [r[0] for r in rows],
          "Units": [r[1] for r in rows],
          "Cost": [r[2] for r in rows]})
