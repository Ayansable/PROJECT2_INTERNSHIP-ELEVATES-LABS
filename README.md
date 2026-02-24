# PROJECT2_INTERNSHIP-ELEVATES-LABS
Password Strength Analyzer with Custom Wordlist Generator
# 🔐 Password Strength Analyzer with Custom Wordlist Generator

## 📌 Overview
A Python-based security tool that analyzes password strength and generates custom wordlists using user-provided data. Built for cybersecurity learning and ethical testing.

## 🚀 Features
- Password strength analysis using zxcvbn
- Entropy calculation
- Crack time estimation
- Custom wordlist generation
- Leetspeak & common pattern mutations
- Command-line interface (argparse)

## 🛠 Tech Stack
- Python 3
- argparse
- zxcvbn
- NLTK

## ⚙️ Usage

### Analyze Password
python main.py --analyze "Password123!"

### Generate Wordlist
python main.py --generate --name John --dob 1998 --pet Rocky

## 📂 Output
- Strength score (0–4)
- Entropy value
- Crack time estimate
- Generated wordlist saved as custom_wordlist.txt

## ⚠️ Disclaimer
For educational and ethical cybersecurity purposes only.
