import streamlit as st
import plotly.graph_objects as go
import pandas as pd
import time
from monitor import *

st.set_page_config(
    page_title="DevOps Monitoring Dashboard",
    page_icon="📊",
    layout="wide"
)

# Load CSS
with open("assets/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

st.markdown(
    '<h1 class="dashboard-title">🚀 DevOps System Monitoring Dashboard</h1>',
    unsafe_allow_html=True
)

# Sidebar navigation
st.sidebar.title("Navigation")
page = st.sidebar.radio(
    "Go to",
    ["Overview", "Performance", "Processes", "Network"]
)

# ---------------- OVERVIEW ----------------

if page == "Overview":

    cpu = get_cpu_usage()
    memory = get_memory()
    disk = get_disk()
    info = get_system_info()

    col1, col2, col3 = st.columns(3)

    col1.metric("CPU Usage", f"{cpu}%")
    col2.metric("Memory Usage", f"{memory.percent}%")
    col3.metric("Disk Usage", f"{disk.percent}%")

    st.divider()

    st.subheader("System Information")

    col1, col2, col3 = st.columns(3)

    col1.metric("Hostname", info["hostname"])
    col2.metric("Operating System", info["os"])
    col3.metric("CPU Cores", info["cpu_cores"])

# ---------------- PERFORMANCE ----------------

elif page == "Performance":

    st.subheader("Live CPU & Memory Usage")

    cpu_history = []
    mem_history = []

    placeholder = st.empty()

    while True:

        cpu = get_cpu_usage()
        mem = get_memory()

        cpu_history.append(cpu)
        mem_history.append(mem.percent)

        if len(cpu_history) > 30:
            cpu_history.pop(0)
            mem_history.pop(0)

        fig = go.Figure()

        fig.add_trace(go.Scatter(
            y=cpu_history,
            mode="lines",
            name="CPU Usage"
        ))

        fig.add_trace(go.Scatter(
            y=mem_history,
            mode="lines",
            name="Memory Usage"
        ))

        fig.update_layout(
            template="plotly_dark",
            height=400,
            title="System Performance"
        )

        placeholder.plotly_chart(fig, use_container_width=True)

        time.sleep(2)

# ---------------- PROCESSES ----------------

elif page == "Processes":

    st.subheader("Top CPU Consuming Processes")

    processes = get_top_processes()

    df = pd.DataFrame(processes)

    st.dataframe(df, use_container_width=True)

# ---------------- NETWORK ----------------

elif page == "Network":

    st.subheader("Network Statistics")

    net = get_network()

    col1, col2 = st.columns(2)

    col1.metric("Bytes Sent", f"{net.bytes_sent / 1024 / 1024:.2f} MB")
    col2.metric("Bytes Received", f"{net.bytes_recv / 1024 / 1024:.2f} MB")
