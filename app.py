import streamlit as st
import hashlib
import os
import json
import csv
import time
import pandas as pd
from datetime import datetime

st.set_page_config(
    page_title="File Integrity Monitoring System",
    page_icon="🔐",
    layout="wide"
)

st.title("🔐 File Integrity Monitoring System")
st.write("Real-Time File Monitoring and Security Analytics Dashboard")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FOLDER = os.path.join(BASE_DIR, "monitored_folder")
BASELINE = os.path.join(BASE_DIR, "baseline.json")
LOG_FILE = os.path.join(BASE_DIR, "activity_log.csv")

os.makedirs(FOLDER, exist_ok=True)


def get_file_hash(path):
    sha256 = hashlib.sha256()

    with open(path, "rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


def scan_folder():
    files = {}

    for root, dirs, filenames in os.walk(FOLDER):
        for filename in filenames:
            path = os.path.join(root, filename)
            relative_path = os.path.relpath(path, FOLDER)

            files[relative_path] = get_file_hash(path)

    return files


def save_baseline():
    files = scan_folder()

    with open(BASELINE, "w") as file:
        json.dump(files, file, indent=4)


def load_baseline():
    if os.path.exists(BASELINE):
        with open(BASELINE, "r") as file:
            return json.load(file)

    return None


def record_event(event, filename):
    file_exists = os.path.exists(LOG_FILE)

    with open(LOG_FILE, "a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "Date and Time",
                "Event",
                "File Name"
            ])

        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            event,
            filename
        ])


st.subheader("📁 Monitoring Folder")
st.code(FOLDER)

if st.button("Register Original Files"):
    save_baseline()
    st.session_state.logged_events = set()
    st.success("Original file baseline registered successfully!")
    st.rerun()


@st.fragment(run_every="2s")
def monitor_files():

    original = load_baseline()

    if original is None:
        st.warning("Please register original files before monitoring.")
        return

    if "logged_events" not in st.session_state:
        st.session_state.logged_events = set()

    current = scan_folder()

    added = set(current) - set(original)
    deleted = set(original) - set(current)

    modified = {
        name for name in set(original) & set(current)
        if original[name] != current[name]
    }

    unchanged = {
        name for name in set(original) & set(current)
        if original[name] == current[name]
    }

    events = {}

    for name in modified:
        events[("MODIFIED", name)] = "File Modified"

    for name in added:
        events[("ADDED", name)] = "New File Added"

    for name in deleted:
        events[("DELETED", name)] = "File Deleted"

    active_events = set(events)

    for event_key, description in events.items():
        if event_key not in st.session_state.logged_events:
            record_event(description, event_key[1])

    st.session_state.logged_events = active_events

    st.divider()
    st.subheader("🛡️ Live File Integrity Status")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Unchanged Files", len(unchanged))
    col2.metric("Modified Files", len(modified))
    col3.metric("Added Files", len(added))
    col4.metric("Deleted Files", len(deleted))

    if modified:
        st.error("⚠️ WARNING! File modification detected!")

        for name in sorted(modified):
            st.write("Modified:", name)

    if added:
        st.warning("New files detected!")

        for name in sorted(added):
            st.write("Added:", name)

    if deleted:
        st.error("File deletion detected!")

        for name in sorted(deleted):
            st.write("Deleted:", name)

    if not active_events:
        st.success("All registered files are unchanged.")

    st.caption("Last scanned: " + time.strftime("%H:%M:%S"))

    st.divider()
    st.subheader("📋 Security Activity Report")

    if os.path.exists(LOG_FILE):
        df = pd.read_csv(LOG_FILE)

        if not df.empty:
            st.dataframe(
                df,
                use_container_width=True,
                hide_index=True
            )

            st.download_button(
                "⬇️ Download Security Report",
                data=df.to_csv(index=False).encode("utf-8"),
                file_name="security_activity_report.csv",
                mime="text/csv"
            )
        else:
            st.info("No security events recorded yet.")
    else:
        st.info("Activity report will appear after detecting changes.")

    st.divider()
    st.subheader("📊 Security Analytics")

    if os.path.exists(LOG_FILE):
        df = pd.read_csv(LOG_FILE)

        if not df.empty:

            event_counts = df["Event"].value_counts()

            st.write("File Security Events")
            st.bar_chart(event_counts)

            col1, col2, col3, col4 = st.columns(4)

            col1.metric("Total Events", len(df))

            col2.metric(
                "Modified",
                len(df[df["Event"] == "File Modified"])
            )

            col3.metric(
                "Added",
                len(df[df["Event"] == "New File Added"])
            )

            col4.metric(
                "Deleted",
                len(df[df["Event"] == "File Deleted"])
            )

        else:
            st.info("No security analytics available yet.")

    else:
        st.info("Analytics will appear after detecting file changes.")


monitor_files()