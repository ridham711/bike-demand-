import joblib, pandas as pd, plotly.express as px, streamlit as st
st.set_page_config(page_title="Bike-Sharing Demand", layout="wide")
@st.cache_data
def load_data(): return pd.read_csv("bikes_clean.csv", parse_dates=["date","datetime"])
@st.cache_resource
def load_model(): return joblib.load("bike_model.joblib")
bikes, model = load_data(), load_model()
st.title("Bike-Sharing Demand Dashboard")
years = st.sidebar.multiselect("Year", [2011,2012], default=[2011,2012])
names = ["Winter","Spring","Summer","Fall"]
seasons = st.sidebar.multiselect("Season", names, default=names)
view = bikes[bikes.year.isin(years) & bikes.season_name.isin(seasons)]
if view.empty: st.warning("No data for this selection."); st.stop()
daily = view.groupby("date").cnt.sum()
a,b,c,d = st.columns(4)
a.metric("Total rides", f"{view.cnt.sum():,}"); b.metric("Avg rides per day", f"{daily.mean():,.0f}")
c.metric("Casual share", f"{view.casual.sum()/view.cnt.sum():.0%}")
d.metric("Busiest hour", f"{view.groupby('hr').cnt.mean().idxmax()}:00")
l,r = st.columns(2)
l.plotly_chart(px.line(view.groupby(["hr","day_type"]).cnt.mean().reset_index(), x="hr", y="cnt", color="day_type", title="Average rides by hour"))
r.plotly_chart(px.bar(view.groupby("weather").cnt.mean().reset_index(), x="weather", y="cnt", title="Average rides by weather"))
st.plotly_chart(px.line(daily.reset_index(), x="date", y="cnt", title="Daily rides"))
st.subheader("Demand predictor (2012, wind speed fixed)")
a,b,c = st.columns(3)
hour = a.slider("Hour",0,23,8); working = b.radio("Day type",["Working day","Weekend / holiday"])=="Working day"
wx = c.selectbox("Weather",[1,2,3],format_func=lambda k:{1:"Clear",2:"Mist / cloudy",3:"Light rain / snow"}[k])
temp = a.slider("Temperature (C)",-5,38,20); hum = b.slider("Humidity (%)",0,100,60); month = c.slider("Month",1,12,6)
season = [1,1,2,2,2,3,3,3,4,4,4,1][month-1]
row = pd.DataFrame([dict(hr=hour,workingday=int(working),holiday=0,weekday=3 if working else 0,mnth=month,season=season,yr=1,weathersit=wx,temp_c=temp,feels_like_c=temp,humidity_pct=hum,wind_speed=10)])
st.metric("Predicted rides in that hour", f"{int(model.predict(row[list(model.feature_names_in_)])[0]):,}")
