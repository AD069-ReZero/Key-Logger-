# 🛡️ Ethical Keylogger (Educational Project)

This is a basic keylogger built in Python, designed **strictly for educational purposes** and use in **controlled lab environments only**.

## ⚠️ Legal & Ethical Disclaimer

> ❗ This tool is **not intended for malicious use**. Using keyloggers without user consent is **illegal and unethical**. Always get proper **authorization**.

---

## 📦 Project Structure

```
ethical-keylogger/
├── keylogger_client.py    # Captures keystrokes and sends them to a server
├── keylogger_server.py    # Receives keystrokes and prints them
├── README.md              # Project info and legal notice
└── LICENSE                # MIT License
```

---

## 🚀 How to Use (Lab Only)

### 1. Run the Server (Receiver)
```bash
python3 keylogger_server.py
```

### 2. Run the Keylogger (Client)
> In the same machine or different VM with IP updated in `keylogger_client.py`
```bash
python3 keylogger_client.py
```

---

## 🧠 Educational Purpose

This project demonstrates:
- Keyboard input capturing using `pynput`
- Basic TCP socket programming
- Secure ethical hacking principles

---

## 🔐 License

MIT License - Free for educational & non-commercial use.
