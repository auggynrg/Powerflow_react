import streamlit as st
import folium
from streamlit_folium import st_folium
import random

st.set_page_config(page_title="Grid Tycoon", page_icon="⚡", layout="wide")

# ====================== GAME STATE ======================
if "initialized" not in st.session_state:
    st.session_state.initialized = True
    st.session_state.money = 75000
    st.session_state.customers = 1800
    st.session_state.reliability = 88
    st.session_state.day = 1
    st.session_state.events = ["Welcome to Grid Tycoon. Build your empire."]
    st.session_state.feeders = [
        {"name": "Feeder Alpha", "path": [[34.05, -118.25], [34.06, -118.24], [34.07, -118.23]], "status": "Healthy", "load": 3.2}
    ]
    st.session_state.upgrades = {
        "crews": 1,
        "reclosers": 2,
        "automation": 0,
        "capacity": 1
    }

# ====================== SIDEBAR ======================
with st.sidebar:
    st.header("⚡ Actions")
    
    st.subheader("Build")
    if st.button("New Feeder — $28,000"):
        if st.session_state.money >= 28000:
            st.session_state.money -= 28000
            base_lat = 34.05 + random.uniform(-0.03, 0.04)
            base_lon = -118.25 + random.uniform(-0.03, 0.04)
            new_path = [
                [base_lat, base_lon],
                [base_lat + 0.012, base_lon + 0.01],
                [base_lat + 0.022, base_lon + 0.018]
            ]
            st.session_state.feeders.append({
                "name": f"Feeder {chr(65 + len(st.session_state.feeders))}",
                "path": new_path,
                "status": "Healthy",
                "load": round(random.uniform(2.1, 4.5), 1)
            })
            st.session_state.customers += random.randint(450, 780)
            st.session_state.events.append(f"Day {st.session_state.day}: New feeder energized")
        else:
            st.error("Insufficient funds")

    st.subheader("Upgrades")
    if st.button("Hire Crew — $9,500"):
        if st.session_state.money >= 9500:
            st.session_state.money -= 9500
            st.session_state.upgrades["crews"] += 1
            st.session_state.reliability = min(99, st.session_state.reliability + 4)
            st.session_state.events.append(f"Day {st.session_state.day}: New crew on duty")
    
    if st.button("Install Reclosers — $14,000"):
        if st.session_state.money >= 14000:
            st.session_state.money -= 14000
            st.session_state.upgrades["reclosers"] += 2
            st.session_state.reliability = min(99, st.session_state.reliability + 5)
            st.session_state.events.append(f"Day {st.session_state.day}: Reclosers installed")

    if st.button("Automation System — $35,000"):
        if st.session_state.money >= 35000:
            st.session_state.money -= 35000
            st.session_state.upgrades["automation"] += 1
            st.session_state.reliability = min(99, st.session_state.reliability + 8)
            st.session_state.events.append(f"Day {st.session_state.day}: SCADA automation online")

    st.divider()
    if st.button("▶ Advance Day", type="primary"):
        # Income
        income = st.session_state.customers * random.uniform(2.1, 2.8)
        st.session_state.money += income
        
        # Random events
        roll = random.random()
        if roll < 0.18:
            lost = random.randint(120, 380)
            st.session_state.customers = max(600, st.session_state.customers - lost)
            st.session_state.reliability -= 7
            # Mark a feeder as outage
            if st.session_state.feeders:
                victim = random.choice(st.session_state.feeders)
                victim["status"] = "Outage"
            st.session_state.events.append(f"Day {st.session_state.day}: Major outage — lost {lost} customers")
        elif roll < 0.35:
            st.session_state.events.append(f"Day {st.session_state.day}: Storm warning — reliability at risk")
        
        # Recovery
        st.session_state.reliability = min(99, st.session_state.reliability + (0.6 * st.session_state.upgrades["crews"]))
        st.session_state.day += 1
        
        # Reset some outages over time
        for f in st.session_state.feeders:
            if f["status"] == "Outage" and random.random() < 0.4:
                f["status"] = "Healthy"

# ====================== MAIN UI ======================
st.markdown(f"### Day {st.session_state.day}")

m1, m2, m3, m4 = st.columns(4)
m1.metric("💰 Cash", f"${st.session_state.money:,.0f}")
m2.metric("👥 Customers", f"{st.session_state.customers:,}")
m3.metric("⚡ Reliability", f"{st.session_state.reliability:.0f}%")
m4.metric("Feeders", len(st.session_state.feeders))

st.divider()

col_map, col_side = st.columns([3, 2])

with col_map:
    st.subheader("Your Distribution Network")
    m = folium.Map(location=[34.07, -118.22], zoom_start=13)
    
    for feeder in st.session_state.feeders:
        color = "#22c55e" if feeder["status"] == "Healthy" else "#ef4444"
        folium.PolyLine(feeder["path"], color=color, weight=6, opacity=0.9,
                        popup=f"{feeder['name']} | {feeder['load']} MW | {feeder['status']}").add_to(m)
    
    folium.Marker([34.05, -118.25], popup="Main Substation", icon=folium.Icon(color="blue", icon="bolt")).add_to(m)
    st_folium(m, width=800, height=520)

with col_side:
    st.subheader("Upgrades Owned")
    st.write(f"🛠️ Crews: **{st.session_state.upgrades['crews']}**")
    st.write(f"🔄 Reclosers: **{st.session_state.upgrades['reclosers']}**")
    st.write(f"🤖 Automation: **{st.session_state.upgrades['automation']}**")
    
    st.subheader("Event Log")
    for e in st.session_state.events[-8:][::-1]:
        st.caption(e)

st.caption("Keep reliability high. Expand carefully. Survive storms. Become the Grid Tycoon.")