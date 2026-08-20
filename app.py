import streamlit as st
import pandas as pd

st.set_page_config(page_title="Flat Maintenance App", layout="centered")
st.title("🏢 सोसाइटी मेंटेनेंस हिसाब-किताब")

# डेटा लोड करना
try:
    df = pd.read_csv("maintenance_data.csv")
except FileNotFoundError:
    st.error("maintenance_data.csv फाइल नहीं मिली!")
    st.stop()

# कुल हिसाब की समरी (KPIs)
total_expected = df['Monthly_Charge'].sum()
total_collected = df['Amount_Paid'].sum()
total_pending = total_expected - total_collected

col1, col2, col3 = st.columns(3)
col1.metric("कुल बजट", f"₹{total_expected}")
col2.metric("जमा हुआ", f"₹{total_collected}", delta=f"₹{total_collected}")
col3.metric("बाकी है", f"₹{total_pending}", delta=f"-₹{total_pending}", delta_color="inverse")

st.divider()

# लाइव डेटा टेबल
st.subheader("📊 इस महीने का लाइव रिकॉर्ड")
st.dataframe(df.style.highlight_max(axis=0, subset=['Amount_Paid']), use_container_width=True)

st.divider()

# डिफॉल्टर लिस्ट (जिन्होंने पैसे नहीं दिए)
st.subheader("⚠️ बाकी पैसे वाले फ्लैट्स")
unpaid_flats = df[df['Status'] != 'Paid']
if not unpaid_flats.empty:
    for idx, row in unpaid_flats.iterrows():
        pending = row['Monthly_Charge'] - row['Amount_Paid']
        st.warning(f"**{row['Name']}**: ₹{pending} बाकी है ({row['Status']})")
else:
    st.success("🎉 इस महीने सबका मेंटेनेंस फुल जमा है!")