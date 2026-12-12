
import socket
import urllib.request
import urllib.error
from datetime import datetime

client = input("اسم العميل: ")
target = input("IP: ")
date_now = datetime.now().strftime("%Y-%m-%d %H:%M")

ports = [21, 22, 80, 443, 8080, 3306]
wordlist = ["admin", "login", "secret.txt", "flag.txt", "backup_2024.txt", "old_data.txt", "config_bak.txt", "hidden_notes.txt", "db_dump.txt", "private.txt"]

ports_html = ""
for port in ports:
    s = socket.socket()
    s.settimeout(1)
    try:
        s.connect((target, port))
        print("Port", port, "OPEN")
        ports_html += "<tr><td>" + str(port) + "</td><td style='color:green'><b>OPEN</b></td></tr>"
        s.close()
    except:
        print("Port", port, "CLOSED")
        ports_html += "<tr><td>" + str(port) + "</td><td style='color:red'>CLOSED</td></tr>"
        s.close()

dirs_html = ""
for word in wordlist:
    url = "http://" + target + ":8080/" + word
    try:
        res = urllib.request.urlopen(url, timeout=2)
        print("FOUND:", word)
        dirs_html += "<tr><td>/" + word + "</td><td>" + str(res.status) + "</td><td style='color:green'><b>FOUND</b></td></tr>"
    except:
        print("Not found:", word)

html = "<html><head><meta charset='utf-8'><title>Report</title>"
html += "<style>body{font-family:sans-serif;background:#f1f5f9;padding:20px}.box{background:white;max-width:700px;margin:auto;padding:25px;border-radius:15px}table{width:100%;border-collapse:collapse}th,td{padding:10px;border-bottom:1px solid #ddd;text-align:left}th{background:#0f172a;color:white}</style></head><body><div class='box'>"
html += "<h1>Security Scan Report</h1>"
html += "<p><b>Client:</b> " + client + "<br><b>Target:</b> " + target + "<br><b>Date:</b> " + date_now + "</p>"
html += "<h2>Open Ports</h2><table><tr><th>Port</th><th>Status</th></tr>" + ports_html + "</table>"
html += "<h2>Found Files</h2><table><tr><th>Path</th><th>Code</th><th>Status</th></tr>" + dirs_html + "</table>"
html += "<p><b>Recommendation:</b> Close unused ports and remove old backup files.</p>"
html += "<p style='font-size:12px;color:gray;text-align:center'>Authorized testing only - Hassan Security Tool Pro</p>"
html += "</div></body></html>"

open("pro_report.html", "w").write(html)
print("Done - Saved to pro_report.html")
