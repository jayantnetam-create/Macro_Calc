import streamlit as st

st.title("🏋️ Macro Calculator")
st.write("Calculate your daily macronutrient needs based on your TDEE.")

# Inputs
weight = st.number_input("Enter your weight (kg)", min_value=1.0, step=0.5)
activity = st.selectbox("Activity level", ["sedentary", "lightly active", "moderately active", "very active", "extra active"])
goal = st.selectbox("Your goal", ["lose", "maintain", "gain"])

if goal != "maintain":
    target_weight = st.number_input("Enter your target weight (kg)", min_value=1.0, step=0.5)
else:
    target_weight = weight

# Calculate button
if st.button("Calculate"):

    # TDEE
    multipliers = {"sedentary": 25, "lightly active": 30, "moderately active": 35, "very active": 40, "extra active": 45}
    tdee = weight * multipliers[activity]

    if goal == "lose":
        if target_weight >= weight:
            st.error("❌ Target weight must be less than current weight for weight loss.")
            st.stop()
        tdee -= 500
    elif goal == "gain":
        if target_weight <= weight:
            st.error("❌ Target weight must be greater than current weight for weight gain.")
            st.stop()
        tdee += 500

    # Results
    st.success("✅ Your Daily Targets")
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Calories", f"{round(tdee)} kcal")
    col2.metric("Protein", f"{round(1.6*target_weight)}–{round(2.2*target_weight)}g")
    col3.metric("Fat", f"{round(0.5*target_weight)}–{round(1.0*target_weight)}g")
    col4.metric("Carbs", f"{round(3.0*target_weight)}–{round(5.0*target_weight)}g")
