import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Title
st.title("Macroeconomic Policy Simulator")

# Sliders
interestRate = st.slider("Interest Rate (%)", 1, 15, 5)

governmentSpending = st.slider("Government Spending", 1, 10, 5)

# Calculations
inflation = governmentSpending * 0.8 - interestRate * 0.3 + 2

unemployment = 8 - governmentSpending * 0.4 + interestRate * 0.2

gdpGrowth = governmentSpending * 0.5 - interestRate * 0.1 + 1

# Metric Boxes
col1, col2, col3 = st.columns(3)

col1.metric("Inflation", str(round(inflation, 2)) + "%")

col2.metric("Unemployment", str(round(unemployment, 2)) + "%")

col3.metric("GDP Growth", str(round(gdpGrowth, 2)) + "%")

# Economic Warnings
if inflation > 6:
    st.warning("High inflation detected")

elif unemployment > 7:
    st.warning("High unemployment detected")

else:
    st.success("Economy stable")

# Graph Data
data = {
    "Indicator": ["Inflation", "Unemployment", "GDP Growth"],
    "Value": [inflation, unemployment, gdpGrowth]
}

# Create DataFrame
df = pd.DataFrame(data)

# Create Graph
fig, ax = plt.subplots()

ax.bar(df["Indicator"], df["Value"])

ax.set_ylabel("Percentage")

ax.set_title("Economic Indicators")

# Show Graph
st.pyplot(fig)

# Explanation Section
st.subheader("Economic Analysis")

st.write("""
Higher interest rates reduce aggregate demand,
which may lower inflation.

Government spending stimulates economic activity
and increases GDP growth.

Economic policy involves trade-offs between
inflation, unemployment, and growth.
""")


