st.title("expense tracker")
if "expenses" not in
st.session_state:
st.session_state.expenses=[]
date=st.date_input("date")
category=st.selectbox("category",
["food","travel","shopping","bills","education","other"]
)
amount=st.number_input("amount($)",
min_value=0.0,step=10.0)
description=
st.text_input("description")
if st.button("add expense"):
if amount>0:
st.session_state.expenses.append({"date":date,
"category":category,
"amount":amount,
"description":
description
})
st.success("expenses added successfully!")
else:
st.warning("please enter a valid amount.")
if st.session_state.expenses:
df=
pd.dataframe(st.session_state.expenses)
st.dataframe(df,
use_container_width=true)
total=df["amount"].sum()
st.metric("total expenses",
f"${total:2f}")
st.subheader("category-wise expenses")
category_total=
df.groupby("category")
["amount"].sum()
st.bar_chat(category_total)
else:
st.info("no expenses added yet.")
