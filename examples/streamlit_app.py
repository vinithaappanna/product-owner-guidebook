"""Optional Streamlit version of the Day 11 dashboard. Not part of CI.

  pip install streamlit
  PYTHONPATH=src streamlit run examples/streamlit_app.py
"""
import streamlit as st

from pogs import metrics, prioritize

st.title("ClinicFlow product dashboard (synthetic data)")
items = prioritize.load_items("data/clinicflow_backlog.csv")
events = metrics.load_events("data/clinicflow_events.csv")

st.header("Backlog ranked by RICE")
st.dataframe([{"id": i.id, "title": i.title, "rice": round(s), "moscow": i.moscow, "confidence": i.confidence}
              for i, s in prioritize.rank(items)])

st.header("Onboarding funnel")
steps = ["signup", "connect_calendar", "send_first_reminder"]
st.bar_chart({s: n for s, n, _ in metrics.funnel(events, steps)})

st.header("Weekly retention")
st.bar_chart(metrics.weekly_retention(events, "signup", "send_reminder", 4))
