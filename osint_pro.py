
import socket
import urllib.request

domain = input("Domain: ")
domain = domain.replace("https://", "").replace("http://", "").replace("/", "")

try:
    ip = socket.gethostbyname(domain)
except:
    ip = "Not Found"

print("IP:", ip)

subs_html = ""
subs = ["www", "mail", "blog", "shop", "admin", "api"]
for s in subs:
    full = s + "." + domain
    try:
        sub_ip = socket.gethostbyname(full)
        print("FOUND:", full)
        subs_html += "<tr><td>" + full + "</td><td>" + sub_ip + "</td><td style='color:green'><b>FOUND</b></td></tr>"
    except:
        subs_html += "<tr><td>" + full + "</td><td>-</td><td style='color:red'>Not Found</td></tr>"

server_info = "Unknown"
try:
    req = urllib.request.Request("https://" + domain, method="HEAD")
    res = urllib.request.urlopen(req, timeout=5)
    server_info = res.headers.get("Server", "Unknown")
    print("Server:", server_info)
except Exception as e:
    print("Server check failed")

html = "<html><head><meta charset='utf-8'><title>OSINT Report</title>"
html += "<style>body{font-family:sans-serif;background:#f1f5f9;padding:20px}.box{background:white;max-width:700px;margin:auto;padding:25px;border-radius:15px}table{width:100%;border-collapse:collapse}th,td{padding:10px;border-bottom:1px solid #ddd;text-align:left}th{background:#0f172a;color:white}</style></head><body><div class='box'>"
html += "<h1>OSINT Report</h1>"
html += "<p><b>Domain:</b> " + domain + "<br><b>IP:</b> " + ip + "<br><b>Server:</b> " + server_info + "</p>"
html += "<h2>Subdomains</h2><table><tr><th>Subdomain</th><th>IP</th><th>Status</th></tr>" + subs_html + "</table>"
html += "<p><b>Note:</b> This report is based on public information only.</p>"
html += "<p style='font-size:12px;color:gray;text-align:center'>Hassan Security Tool - OSINT Pro</p>"
html += "</div></body></html>"

open("osint_report.html", "w").write(html)
print("Done - Saved to osint_report.html")~
