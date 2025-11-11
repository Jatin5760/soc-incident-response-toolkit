# SOC Incident Response Automation Toolkit

An automated incident response toolkit designed for Security Operations Centers (SOC) to streamline threat analysis by analyzing suspicious IPs, domains, and file hashes using threat intelligence APIs.

## 🎯 Features
- **IP Reputation Check**: Validate and assess IP addresses against threat intelligence databases
- **Domain Analysis**: Check domain reputation and identify malicious domains
- **File Hash Lookup**: Analyze suspicious file hashes (MD5, SHA256) for malware detection
- **Automated Reporting**: Generate JSON/CSV reports for incident documentation
- **IOC Extraction**: Extract Indicators of Compromise from security logs

## 🛠️ Technologies Used
- **Language**: Python 3.x
- **APIs**: VirusTotal, AbuseIPDB
- **Libraries**: requests, python-whois, dnspython, validators
- **Use Case**: Threat Intelligence, Incident Response, SOC Automation

## 📦 Installation
```bash
# Clone the repository
git clone https://github.com/Jatin5760/soc-incident-response-toolkit.git
cd soc-incident-response-toolkit

# Install dependencies
pip install -r requirements.txt

# Configure API keys in config.py
```

## 🚀 Usage

### Analyze Suspicious IP
```bash
python incident_analyzer.py --ip 192.168.1.100
```

### Check Domain Reputation
```bash
python incident_analyzer.py --domain suspicious-site.com
```

### Analyze File Hash
```bash
python incident_analyzer.py --hash 44d88612fea8a8f36de82e1278abb02f
```

## 📊 Sample Output
```json
{
  "ip": "192.168.1.100",
  "reputation": "malicious",
  "abuse_score": 85,
  "recommendation": "BLOCK"
}
```

## 🎯 Use Cases
- **Tier-1 SOC Analyst Tasks**: Automate repetitive threat intelligence lookups
- **Incident Triage**: Quickly assess the severity of security alerts
- **Threat Hunting**: Enrich IOCs with real-time threat intelligence
- **Security Monitoring**: Continuous monitoring and alerting for suspicious activities

## 🔒 Security Best Practices
- Never commit API keys to the repository
- Use environment variables for sensitive credentials
- Implement rate limiting to avoid API throttling
- Validate all inputs to prevent injection attacks

## 📈 Future Enhancements
- [ ] SIEM integration (Splunk, ELK Stack)
- [ ] Real-time alerting via Slack/Email
- [ ] Machine learning for anomaly detection
- [ ] Web dashboard for visualization
- [ ] Multi-threaded batch processing

## 👨‍💻 Author
**Jatin Sharma**  
Security Operations Analyst | Cybersecurity Enthusiast  
[LinkedIn](https://www.linkedin.com/in/jatin-sharma14/) | [GitHub](https://github.com/Jatin5760)

## 📝 License
MIT License - Free for educational and commercial use