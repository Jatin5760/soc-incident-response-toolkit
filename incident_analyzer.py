#!/usr/bin/env python3
"""
SOC Incident Response Toolkit
Author: Jatin Sharma
"""

import argparse
import json
from datetime import datetime
from threat_intel import check_ip_reputation, check_domain_reputation, check_file_hash

def analyze_ip(ip_address):
    """Analyze suspicious IP"""
    print(f"\n[*] Analyzing IP: {ip_address}")
    result = check_ip_reputation(ip_address)
    print_result(result)
    return result

def analyze_domain(domain):
    """Analyze domain"""
    print(f"\n[*] Analyzing Domain: {domain}")
    result = check_domain_reputation(domain)
    print_result(result)
    return result

def analyze_hash(file_hash):
    """Analyze file hash"""
    print(f"\n[*] Analyzing Hash: {file_hash}")
    result = check_file_hash(file_hash)
    print_result(result)
    return result

def print_result(result):
    """Print analysis result"""
    print("\n" + "="*50)
    for key, value in result.items():
        print(f"{key.upper()}: {value}")
    print("="*50 + "\n")

def main():
    parser = argparse.ArgumentParser(description='SOC Incident Response Toolkit')
    parser.add_argument('--ip', help='Analyze IP address')
    parser.add_argument('--domain', help='Analyze domain')
    parser.add_argument('--hash', help='Analyze file hash')
    
    args = parser.parse_args()
    
    if args.ip:
        analyze_ip(args.ip)
    elif args.domain:
        analyze_domain(args.domain)
    elif args.hash:
        analyze_hash(args.hash)
    else:
        parser.print_help()

if __name__ == '__main__':
    main()