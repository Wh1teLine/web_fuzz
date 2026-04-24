# 🌐 Web Directory Fuzzer

A fast, multi-threaded directory and file discovery tool written in Python. This tool (similar to DirBuster or Gobuster) is used to find hidden paths, admin panels, and sensitive files on a web server.

## 📌 Features
- **Multi-Threading:** Uses concurrent HTTP GET requests to scan targets at high speeds.
- **SSL Bypass:** Automatically bypasses SSL certificate verification to easily test internal servers, local development environments, or untrusted certs.
- **User-Agent Spoofing:** Masks the fuzzer as a legitimate Chrome browser to evade basic filtering.
- **Built-in Wordlist:** Includes a default wordlist of common sensitive files and directories (`.env`, `admin`, `config.php`, `wp-login.php`, etc.).

## 🚀 Usage

1. Clone or download this repository.
2. Open your terminal/Command Prompt.
3. Run the script:
   ```bash
   python web_fuzzer.py
   ```
4. Enter the target URL when prompted (e.g., `http://192.168.1.100` or `https://example.com`).

## ⚠️ Disclaimer
**Educational Purposes Only!**  
This tool is strictly for educational purposes, ethical hacking, and testing systems you own or have explicit permission to test (e.g., Bug Bounty programs). The author is not responsible for any misuse of this tool.
