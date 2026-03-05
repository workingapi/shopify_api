#!/usr/bin/env python3
"""Test script to check which proxies are working"""

import requests
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

PROXIES_LIST = [
    "23.94.4.206:12345:tickets:proxyon145",
    "107.175.34.7:12345:tickets:proxyon145",
    "gr-ath.pvdata.host:8080:g2rTXpNfPdcw2fzGtWKp62yH:nizar1elad2",
    "196.247.205.228:12345:tickets:proxyon145",
    "107.175.81.187:12345:tickets:proxyon145",
    "196.247.205.113:12345:tickets:proxyon145",
    "191.102.165.164:12345:tickets:proxyon145",
    "quebec.oaza.rs:8899:p2s_proxy:oazaCentric",
]

DEFAULT_SITE = "https://shopkindredpeople.com"

def format_proxy(proxy_str):
    if not proxy_str:
        return None
    proxy_str = proxy_str.strip()
    if not proxy_str:
        return None
    if proxy_str.startswith(('http://', 'https://', 'socks4://', 'socks5://')):
        return {'http': proxy_str, 'https': proxy_str}
    parts = proxy_str.split(':')
    if len(parts) == 4:
        host, port, user, password = parts[0], parts[1], parts[2], parts[3]
        final_proxy = f"http://{user}:{password}@{host}:{port}"
        return {'http': final_proxy, 'https': final_proxy}
    if len(parts) == 2:
        final_proxy = f"http://{proxy_str}"
        return {'http': final_proxy, 'https': final_proxy}
    if '@' in proxy_str:
        final_proxy = f"http://{proxy_str}"
        return {'http': final_proxy, 'https': final_proxy}
    raise ValueError("Invalid Proxy Format")

def test_proxy(proxy_str):
    """Test if a proxy can connect to the default site"""
    try:
        proxies = format_proxy(proxy_str)
        session = requests.Session()
        session.proxies.update(proxies)
        session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        })
        
        # Try to connect to the default site
        r = session.get(DEFAULT_SITE, timeout=10, verify=False)
        
        if r.status_code == 200:
            return True, f"OK ({r.status_code})"
        elif r.status_code == 403:
            return False, f"Blocked (403)"
        elif r.status_code == 429:
            return False, f"Rate limited (429)"
        else:
            return False, f"Status: {r.status_code}"
            
    except requests.exceptions.ProxyError:
        return False, "Proxy Error"
    except requests.exceptions.ConnectTimeout:
        return False, "Connect Timeout"
    except requests.exceptions.ReadTimeout:
        return False, "Read Timeout"
    except Exception as e:
        return False, str(e)[:50]

def main():
    print(f"Testing proxies against: {DEFAULT_SITE}")
    print("=" * 70)
    
    working = []
    
    for proxy in PROXIES_LIST:
        status, message = test_proxy(proxy)
        icon = "✅" if status else "❌"
        print(f"{icon} {proxy[:50]:<50} -> {message}")
        if status:
            working.append(proxy)
    
    print("=" * 70)
    print(f"\nWorking proxies: {len(working)}/{len(PROXIES_LIST)}")
    
    if working:
        print("\nRecommended default proxy:")
        print(f'DEFAULT_PROXY = "{working[0]}"')

if __name__ == "__main__":
    main()
