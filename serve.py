import http.server, os
os.chdir("/Users/Sway/Desktop/ATE_SWAYAM")
handler = http.server.SimpleHTTPRequestHandler
httpd = http.server.HTTPServer(("", 3456), handler)
httpd.serve_forever()
