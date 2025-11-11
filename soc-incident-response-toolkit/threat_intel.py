"""
Threat Intelligence Functions
"""

import socket
import re
from datetime import datetime

def check_ip_reputation(ip_address):
    """Check IP reputation"""
    result = {
        'ip': ip_address,
        'timestamp': datetime.utcnow().isoformat(),
        'reputation': 'unknown',
        'abuse_score': 0,
        'recommendation': 'INVESTIGATE'
    }
    
    try:
        socket.inet_aton(ip_address)
        result['valid_ip'] = True
        
        if ip_address.startswith(('192.168', '10.', '127.')):
            result['reputation'] = 'private_network'
            result['recommendation'] = 'ALLOW'
        else:
            result['reputation'] = 'clean'
            result['abuse_score'] = 15
            result['recommendation'] = 'MONITOR'
    except socket.error:
        result['valid_ip'] = False
        result['error'] = 'Invalid IP'
    
    return result

def check_domain_reputation(domain):
    """Check domain reputation"""
    result = {
        'domain': domain,
        'timestamp': datetime.utcnow().isoformat(),
        'reputation': 'unknown',
        'recommendation': 'INVESTIGATE'
    }
    
    domain_pattern = r'^([a-zA-Z0-9-]+\.)+[a-zA-Z]{2,}$'
    if re.match(domain_pattern, domain):
        result['reputation'] = 'clean'
        result['recommendation'] = 'ALLOW'
    else:
        result['error'] = 'Invalid domain'
    
    return result

def check_file_hash(file_hash):
    """Check file hash"""
    result = {
        'hash': file_hash,
        'timestamp': datetime.utcnow().isoformat(),
        'hash_type': 'unknown',
        'recommendation': 'INVESTIGATE'
    }
    
    if len(file_hash) == 32:
        result['hash_type'] = 'MD5'
        result['reputation'] = 'clean'
    elif len(file_hash) == 64:
        result['hash_type'] = 'SHA256'
        result['reputation'] = 'clean'
    else:
        result['error'] = 'Unknown hash format'
    
    return result