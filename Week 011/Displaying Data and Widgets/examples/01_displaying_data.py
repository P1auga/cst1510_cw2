"""
DISPLAYING DATA
=================
Turning a DataFrame into something someone else can actually read.
Run:  streamlit run 01_displaying_data.py
"""

import streamlit as st
import pandas as pd

df = pd.DataFrame({
    "name": ["Router-A", "Switch-1", "AP-Lobby"],
    "open_issues": [12, 3, 0],
    "status": ["WARNING", "OK", "OK"],
})

# --- 1. st.dataframe - interactive, sortable, scrollable -----------

st.dataframe(df)


# --- 2. st.table - static, simpler, no sorting ---------------------

st.table(df.head(2))


# --- 3. st.metric - a big headline number, with an optional delta -----

st.metric("Devices online", 11, delta=-1)


# --- 4. Status messages - colour-coded, instantly readable ---------

st.success("All systems normal")
st.warning("1 device needs attention")
st.error("Firewall unreachable")


# --- TRY IT ------------------------------------------------------------------
# 1. Build a small DataFrame of your own and display it with st.dataframe().
# 2. Show a metric for how many rows are flagged in your DataFrame.
# 3. Use st.success/st.warning/st.error to report your flagged count,
#    choosing the right one based on whether it is 0 or more than 0.

# --- My own additions -------------------------------------------------------
# 1. A small DataFrame of my own.
# 2 and 3. A metric for the flagged rows, then the right status message.

mine = pd.DataFrame({
    "ticket": ["T-1", "T-2", "T-3"],
    "owner": ["sam", "alex", "sam"],
    "open": [1, 0, 1],
})

st.dataframe(mine)

flagged = 0
for value in mine["open"]:
    if value > 0:
        flagged += 1

st.metric("Flagged tickets", flagged)

if flagged == 0:
    st.success("Nothing is flagged.")
elif flagged == len(mine):
    st.error("Every ticket is flagged.")
else:
    st.warning(f"{flagged} of {len(mine)} tickets are flagged.")
