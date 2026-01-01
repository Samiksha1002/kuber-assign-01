from flask import Flask, request
import socket
import netifaces

app = Flask(__name__)

def get_all_ip_addresses():
    ip_info = {}
    for interface in netifaces.interfaces():
        addrs = netifaces.ifaddresses(interface)
        inet = addrs.get(netifaces.AF_INET)
        if inet:
            ip_info[interface] = [addr['addr'] for addr in inet]
    return ip_info

@app.route('/green')
def show_network_info():
    pod_ip = socket.gethostbyname(socket.gethostname())
    hostname = socket.gethostname()
    client_ip = request.remote_addr
    all_ips = get_all_ip_addresses()

    ip_list_html = "".join(
        f"<li><strong>{iface}:</strong> {', '.join(ips)}</li>"
        for iface, ips in all_ips.items()
    )

    return f"""
<!DOCTYPE html>
<html>
<head>
    <title>Flask Kubernetes - GREEN</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            background-color: #f4f6f8;
            margin: 0;
            padding: 0;
        }}
        .container {{
            width: 80%;
            margin: 40px auto;
            background: #ffffff;
            padding: 30px;
            border-radius: 8px;
            box-shadow: 0 0 10px rgba(0,0,0,0.1);
        }}
        .banner {{
            background-color: #2ecc71;
            color: white;
            padding: 15px;
            text-align: center;
            border-radius: 6px;
            font-size: 22px;
            font-weight: bold;
        }}
        h2 {{
            color: #333;
        }}
        p {{
            font-size: 16px;
        }}
        ul {{
            background: #f9f9f9;
            padding: 15px;
            border-radius: 5px;
        }}
        li {{
            margin-bottom: 8px;
        }}
        .footer {{
            margin-top: 30px;
            text-align: center;
            font-size: 14px;
            color: #777;
        }}
    </style>
</head>
<body>

    <div class="container">
        <div class="banner">
            🟢 GREEN Deployment – Live Traffic
        </div>

        <h2>NodePort Load Balancer Demo</h2>

        <p><strong>Pod Hostname:</strong> {hostname}</p>
        <p><strong>Pod IP:</strong> {pod_ip}</p>
        <p><strong>Client IP:</strong> {client_ip}</p>

        <h3>Network Interfaces</h3>
        <ul>
            {ip_list_html}
        </ul>

        <div class="footer">
            Kubernetes Blue-Green Deployment Demo
        </div>
    </div>

</body>
</html>
"""

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
