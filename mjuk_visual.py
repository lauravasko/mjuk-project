import streamlit as st
from mjuk_script import choose_delcost #importing our function from another file

#setting the titles for the page
st.set_page_config(page_title="Mjuk Delivery Calendar", layout="wide")

st.title("Mjuk Delivery Pricing Prototype")
st.write("Valitse tuotteen tiedot ja katso eri päivien toimitushinnat.")

# User inputs the size
size = st.selectbox(
    "Tuotteen koko",
    options=["s", "m", "l"],
    format_func=lambda x: {"s": "Small", "m": "Medium", "l": "Large"}[x]
)
# User inputs the price
cost = st.number_input(
    "Tuotteen hinta (€)",
    min_value=0.0,
    value=100.0,
    step=10.0
)
#creating a button that user can press
if st.button("Laske toimitushinnat"):
    # creates the delivery cost for each day
    # taking the inputs to our delivery cost function
    prices = choose_delcost(size, cost)
    days = ["Ma", "Ti", "Ke", "To", "Pe", "La", "Su"]

    #finding the cheapest day
    min_price = min(prices)

    #the calendar title
    st.subheader("Toimituskalenteri")

    #places for weekdays
    cols = st.columns(7)

    #adding the week days to the columns
    for i, col in enumerate(cols):
        day = days[i]
        price = prices[i]

        #marking the min
        if price == min_price:
            col.markdown(
                f"""
                <div style="
                    background-color:#d4edda;
                    padding:20px;
                    border-radius:12px;
                    text-align:center;
                    border:2px solid #28a745;
                    min-height:140px;
                ">
                    <h4>{day}</h4>
                    <h2>{price:.2f} €</h2>
                    <p><b>Edullisin</b></p>
                </div>
                """,
                unsafe_allow_html=True
            )
        else:
            col.markdown(
                f"""
                <div style="
                    background-color:#f8f9fa;
                    padding:20px;
                    border-radius:12px;
                    text-align:center;
                    border:1px solid #cccccc;
                    min-height:140px;
                ">
                    <h4>{day}</h4>
                    <h2>{price:.2f} €</h2>
                </div>
                """,
                unsafe_allow_html=True
            )

    # summary of the prices
    st.subheader("Hintojen yhteenveto")
    for d, p in zip(days, prices):
        st.write(f"**{d}:** {p:.2f} €")