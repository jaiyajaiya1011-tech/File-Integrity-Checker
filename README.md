🔐 File Integrity Monitoring System

A Python-based cybersecurity application designed to monitor file integrity using SHA-256 cryptographic hashing. It detects unauthorized file modifications, additions, and deletions through continuous folder scanning.

🚀 Features

- SHA-256 Hashing: Generates cryptographic hashes to identify file content changes.
- Original File Registration: Stores baseline hashes for integrity verification.
- Modification Detection: Identifies changes in existing files.
- File Addition Detection: Detects newly added files.
- File Deletion Detection: Identifies removed files.
- Live Monitoring Dashboard: Scans the monitored folder every two seconds.
- Security Activity Log: Records detected security events with timestamps.
- CSV Report Export: Downloads security activity reports.
- Security Analytics: Displays event statistics using charts.

🛠️ Technologies Used

- Python
- Streamlit
- SHA-256 Hashing
- Pandas
- JSON
- CSV

📂 Project Structure

File-Integrity-Checker/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── monitored_folder/
    └── test.txt

⚙️ Installation and Setup

1. Clone the repository

git clone https://github.com/jaiyajaiya1011-tech/File-Integrity-Checker.git

2. Navigate to the project folder

cd File-Integrity-Checker

3. Install dependencies

pip install -r requirements.txt

4. Run the application

python -m streamlit run app.py

5. Open the application

Visit:

http://localhost:8501

🔍 How It Works

1. Place the files you want to monitor inside the "monitored_folder".
2. Click Register Original Files to create the baseline.
3. The application calculates SHA-256 hashes for registered files.
4. The folder is scanned periodically to identify changes.
5. Modified, added, and deleted files are displayed on the dashboard.
6. Security events are recorded in a CSV activity log.
7. Download the security report for further analysis.

📊 Security Monitoring

Security Event| Detection
File Modification| Detects changed file content
File Addition| Identifies newly created files
File Deletion| Detects removed files
File Integrity| Verifies unchanged files

🎯 Project Objective

The objective of this project is to demonstrate file integrity monitoring using cryptographic hashing and Python-based security analysis. It helps identify unexpected file changes and provides a simple dashboard for monitoring file security.

⚠️ Limitations

- Monitoring is performed through periodic folder scanning.
- The baseline and activity log are stored locally.
- The application does not prevent file modifications.
- Local baseline storage is not tamper-proof.

👩‍💻 Developer

Jaiya Dharshini R.S.

GitHub: https://github.com/jaiyajaiya1011-tech

---

⭐ If you find this project useful, consider giving the repository a star!
