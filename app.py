# from time import time

# import requests
# import streamlit as st
# import pandas as pd
# from numpy.random import default_rng as rng

# st.title("Akshana's Finances 📈")
# st.sidebar.header("Major Countries").selectbox("Select a country:", ["US", "Latin America", "Europe", "Asia","Futures" ])

# api_URL = "https://pro-api.coingecko.com/api/v3/coins/bitcoin/history?date=2025-12-30' \
#   --header 'x-cg-pro-api-key: <api-key> "
# resp = requests.get(api_URL)
# data = resp.json()


# print(data.keys())
# Information = data.get("Information",)
# Time_Zone = data.get("Time Zone",)
# Output_Size = data.get("Output Size",)
# Interval = data.get("Interval",)
# Symbol = data.get("Symbol",)
# Last_Refreshed = data.get("Meta Data",).get("3. Last Refreshed",)

# col1, col2, col3, col4, col5, col6 = st.columns(6)
# col1.metric("Information", Information, "In😉")
# col2.metric("Time Zone", Time_Zone,"Time Zone😉")
# col3.metric("Output Size", Output_Size,"Output Size😉")
# col4.metric("Interval", Interval,"Interval😉")
# col5.metric(f"Symbol: {Symbol}","Symbol😉")
# col6.metric(f"Last Refreshed: {Last_Refreshed} data[Majour_Countries][Last_Refreshed]","Last Refreshed😉")

# from urllib import response
# from xml.etree.ElementTree import PI

import streamlit as st
import requests
import pandas as pd
from numpy.random import default_rng as rng


st.title("Akshana's Finances 📈")

st.subheader("Major Countries", divider = "violet")

API_KEY = "W4HBKWBTA3ZFBKY7"

COMPANIES = {
    "North America": {
        "United States": {"Apple": "AAPL", "Microsoft": "MSFT", "Tesla": "TSLA", "Amazon": "AMZN"},
        "Canada": {"Shopify": "SHOP.TRT", "Royal Bank": "RY.TRT", "Enbridge": "ENB.TRT"},
        "Mexico": {"Grupo Bimbo": "BIMBOA.MX", "Cemex": "CEMEXCPO.MX", "America Movil": "AMXL.MX"},
        "Greenland": {"Royal Greenland": "ROYALGRN.CO", "KNI A/S": "KNI.CO", "Nunaoil": "NUNAOIL.CO"},
        "Iceland": {"Marel": "MAREL.IS", "Össur": "OSSUR.IS", "Arion Bank": "ARIONB.IS"},
    },
    "Europe": {
        "United Kingdom": {"Tesco": "TSCO.LON", "Shell": "SHEL.LON", "BP": "BP.LON"},
        "Germany": {"SAP": "SAP.DEX", "Siemens": "SIE.DEX", "Volkswagen": "VOW3.DEX"},
        "Norway": {"Equinor": "EQNR.OL", "DNB": "DNB.OL", "Telenor": "TEL.OL"},
        "France": {"LVMH": "MC.PA", "TotalEnergies": "TTE.PA", "Sanofi": "SAN.PA"},
        "Italy": {"Enel": "ENEL.MI", "Fiat Chrysler": "FCA.MI", "UniCredit": "UCG.MI"},
    },
    "Asia": {
        "India": {"Reliance": "RELIANCE.BSE", "TCS": "TCS.BSE", "Infosys": "INFY.BSE"},
        "China": {"Kweichow Moutai": "600519.SHH", "Alibaba": "BABA.NYSE", "Tencent": "0700.HK"},
        "Sri Lanka": {"John Keells Holdings": "JKH.NSE", "Dialog Axiata": "DIAL.NSE", "Commercial Bank of Ceylon": "COMB.NSE"},
        "Japan": {"Toyota": "7203.T", "Sony": "6758.T", "Nintendo": "7974.T"},
        "South Korea": {"Samsung Electronics": "005930.KQ", "Hyundai Motor": "005380.KQ", "LG Chem": "051910.KQ"},

    },
    "Africa": {
        "South Africa": {"Naspers": "NPN.JO", "Sasol": "SOL.JO", "Standard Bank": "SBK.JO"},
        "Nigeria": {"Dangote Cement": "DANGCEM.LG", "MTN Nigeria": "MTNN.LG", "Guaranty Trust Bank": "GTB.LG"},
        "Egypt": {"Commercial International Bank": "COMI.CA", "Orascom Construction": "OCIC.CA", "Telecom Egypt": "ETEL.CA"},
        "Kenya": {"Safaricom": "SCOM.NR", "Equity Bank": "EQTY.NR", "Kenya Airways": "KQ.NR"},
        "Ghana": {"Ghana Commercial Bank": "GCB.GH", "MTN Ghana": "MTNGH.GH", "Fan Milk": "FML.GH"},
    },
    "Oceania": {
        "Australia": {"BHP": "BHP.AX", "Commonwealth Bank": "CBA.AX", "Woolworths": "WOW.AX"},
        "New Zealand": {"Fisher & Paykel Healthcare": "FPH.NZ", "Auckland International Airport": "AIA.NZ", "Spark New Zealand": "SPK.NZ"},
        "Fiji": {"Fiji Airways": "FIJ.NR", "Fiji Sugar Corporation": "FSC.NR", "Fiji Water": "FW.NR"},
        "Papua New Guinea": {"Bank South Pacific": "BSP.PG", "Oil Search": "OSH.PG", "Newcrest Mining": "NCM.PG"},
        "Samoa": {"Samoa Airways": "SAM.NR", "Samoa Breweries": "SB.NR", "Samoa Shipping Corporation": "SSC.NR"},
    }


}

latlong={
    "Sri Lanka": (6.9355, 80.9612),
    "United Kingdom": (51.5074, -0.1278),
    "India": (20.0, 78.0),
    "Australia": (-33.8688, 151.2093,),
    "United States": (39.9526, -75.1652),
    "Fiji": (-17.7134, 178.0650),
    "New Zealand": (-40.9006, 174.8860),
    "Papua New Guinea": (-6.3150, 143.9555),
    "Samoa": (-13.7590, -172.1046),
    "South Africa": (-30.5595, 22.9375),
    "Nigeria": (9.0820, 8.6753),
    "Egypt": (30.0444, 31.2357),
    "Kenya": (-1.2921, 36.8219),
    "Ghana": (7.9465, -1.0232),
    "Norway": (60.4720, 8.4689),
    "Germany": (51.1657, 10.4515),
    "France": (46.6034, 1.8883),
    "Italy": (41.8719, 12.5674),
    "Canada": (56.1304, -106.3468),
    "Mexico": (23.6345, -102.5528),
    "Greenland": (71.7069, -42.6043),
    "Iceland": (64.9631, -19.0208)
}

def call_api(function, symbol):
    url = "https://www.alphavantage.co/query"
    params = {"function": function, "symbol": symbol, "apikey": API_KEY}
    response = requests.get(url, params=params)
    return response.json()


continent = st.sidebar.selectbox("Continent😉🌍", list(COMPANIES.keys()))
country = st.sidebar.selectbox("Country😉🎌", list(COMPANIES[continent].keys()))
company = st.sidebar.selectbox("Company😉🏢", list(COMPANIES[continent][country].keys()))

latitude, longitude = latlong[country]
symbol = COMPANIES[continent][country][company]
st.write("Stock symbol:", symbol)
# option = st.sidebar.selectbox(
#     "Select a Country", list(latlong.keys()))

# latitude, longitude, country_code = latlong[option]

st.sidebar.header(f"Latitude: {latitude}°N😊")
st.sidebar.header(f"Longitude: {longitude}°E😊")

st.sidebar.header(f"{company} location({country})")


if st.button("Get data😉📊"):
    quote_data = call_api("GLOBAL_QUOTE", symbol)
    history_data = call_api("TIME_SERIES_Daily", symbol)

    if "Global Quote" not in quote_data or not quote_data["Global Quote"]:
            st.error("No data came back. Check your API key or the daily limit.")
            st.write(quote_data)
            st.stop()


    quote = quote_data["Global Quote"]

    st.header(f"{company} ({symbol})")

        
    col1, col2, col3 = st.columns(3)
    col1.metric("Price", quote["05. price"], quote["10. change percent"])
    col2.metric("High today", quote["03. high"])
    col3.metric("Low today", quote["04. low"])
    st.write("Volume:", quote["06. volume"])
    # Add this right before line 102
    st.write("Raw API Response:", history_data)

    if "Time Series (Daily)" in history_data:
        days = history_data["Time Series (Daily)"]
    else:
        st.stop()  # Stops execution safely to inspect the raw response above

    days = history_data["Time Series (Daily)"]
    table = pd.DataFrame(
            {"Date": list(days.keys()), "Close": [float(d["4. close"]) for d in days.values()]}
        )
    table["Date"] = pd.to_datetime(table["Date"])
    table = table.sort_values("Date").set_index("Date")

    st.subheader("Closing price (last 100 days)")
    st.line_chart(table)

    
st.map(pd.DataFrame({"lat": [latitude], "lon": [longitude]}), zoom=3)





st.write("A video to understand about the stock market 😉📈")

st.video("https://www.youtube.com/watch?v=Ah5kLqDmmRA")