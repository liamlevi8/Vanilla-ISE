#   import sys, time
#   from unittest.mock import MagicMock
#   
#   fake = MagicMock()
#   fake.timeout = 86400
#   fake.initialize_ise.return_value = "Done"
#   fake.get_all_NADs.return_value = {"switch-1": "1", "switch-2": "2"}
#   fake.get_nad_ip.return_value = "10.0.0.1"
#   fake.get_device_auth_sessions.return_value = [
#       {"Interface": "Gi1/0/1", "EndpointMAC": "00:11:22:33:44:55", "Status": "Auth",
#        "Method": "dot1x", "Username": "demo", "IPv4": "10.0.0.50", "Vlan": "10"}]
#   fake.get_port_auth_sessions.return_value = {}
#   fake.check_ise_auth_status.return_value = {
#       "Status": "Passed", "MACAddress": "00:11:22:33:44:55", "NAD": "10.0.0.1",
#       "Interface": "Gi1/0/1", "Username": "demo", "IPAddress": "10.0.0.50"}
#   fake.get_device_ports.return_value = {"stacks": {"1": {
#       f"GigabitEthernet1/0/{n}": {
#           "interface_abbr": f"Gi1/0/{n}",
#           "status": "notconnect" if n % 3 == 0 else "connected",
#           "clients": [{"00:11:22:33:44:55": "Unauth" if n % 5 == 0 else "Auth"}] if n % 3 else [],
#       } for n in range(1, 25)}}}
#   fake.read_voucher_list.side_effect = lambda: [
#       {"type": "host", "mac": "001122334455", "group": "AAA-Vouchers",
#        "duration": time.time() + 86400, "user": "demo"}]
#   sys.modules["backend"] = fake
#   
#   from app import app
#   app.run(host="127.0.0.1", port=5000, debug=True)