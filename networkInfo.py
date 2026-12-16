import platform
import re
import socket
import subprocess

# Retrieves various network-related information
class NetworkInfo:
    def __init__(self, hostname=None, local_ip=None, default_gateway=None):
        self.hostname = hostname
        self.local_ip = local_ip
        self.default_gateway = default_gateway

    # Retrieves the computer's hostname and IP address
    # Stores and returns the network information
    def get_network_info(self):
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
                s.settimeout(3)
                s.connect(("8.8.8.8", 80))
                self.local_ip = s.getsockname()[0]
        except OSError:
            try:
                self.local_ip = socket.gethostbyname(socket.gethostname())
            except socket.gaierror:
                self.local_ip = None

        self.hostname = platform.node()
        return self.hostname, self.local_ip

    # Identifies, stores, and returns the default gateway IP address
    def get_default_gateway(self):
        os_name = platform.system()

        if os_name == "Windows":
            try:
                output = subprocess.check_output(
                    ["ipconfig"],
                    text=True,
                    timeout=5,
                    stderr=subprocess.DEVNULL,
                )
            except (subprocess.SubprocessError, OSError):
                output = ""
            gateway_label = re.search(
                r"Default Gateway[ .]*:", output, re.IGNORECASE
            )
            if gateway_label:
                gateway_section = output[gateway_label.end():]
                blank_line = re.search(r"\r?\n\s*\r?\n", gateway_section)
                if blank_line:
                    gateway_section = gateway_section[:blank_line.start()]
                match = re.search(
                    r"([0-9]{1,3}(?:\.[0-9]{1,3}){3})",
                    gateway_section,
                )
            else:
                match = None

        elif os_name == "Darwin": #macOS
            try:
                output = subprocess.check_output(
                    ["route", "-n", "get", "default"],
                    text=True,
                    timeout=5,
                    stderr=subprocess.DEVNULL,
                )
            except (subprocess.SubprocessError, OSError):
                output = ""
            match = re.search(r"gateway:\s*([\d.]+)", output, re.IGNORECASE)

        elif os_name == "Linux":
            try:
                output = subprocess.check_output(
                    ["ip", "route", "show", "default"],
                    text=True,
                    timeout=5,
                    stderr=subprocess.DEVNULL,
                )
            except (subprocess.SubprocessError, OSError):
                output = ""
            match = re.search(r"default via\s+([\d.]+)", output)

        else:
            match = None

        self.default_gateway = match.group(1) if match else None
        return self.default_gateway

    # Tests connectivity to the local router
    def test_gateway(self):
        gateway_ip = self.get_default_gateway()

        if not gateway_ip:
            print("Default gateway not found.")
            return False, None

        param = "-n" if platform.system().lower() == "windows" else "-c"
        command = ["ping", param, "1", gateway_ip]

        try:
            result = subprocess.run(
                command,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                timeout=5,
            )
            is_reachable = result.returncode == 0
        except (subprocess.SubprocessError, OSError):
            is_reachable = False

        return is_reachable, gateway_ip
    
