import socket
import subprocess
import platform
import time
import urllib.request
import urllib.error

# Performs various network diagnostic tests    
class NetworkTester:
    def __init__(self):
        # Maximum timeout for network tests in seconds
        self.timeout = 3
        # Dictionary to store the results of various network tests
        self.results = {}
        # Setting the default host for ping tests to Google's public DNS server
        self.ping_host = "8.8.8.8"
    
    # Perform a ping test to check connectivity to a host
    def ping_test(self, ping_host):
        if platform.system().lower() == "windows":
            param = "-n"
        else:
            param = "-c"

        command = ["ping", param, str(self.timeout), ping_host]

        try:
            result = subprocess.run(
                command,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                timeout=self.timeout,
            )
            is_reachable = result.returncode == 0
            
        except (subprocess.SubprocessError, OSError):
            is_reachable = False

        return is_reachable

    # Accepts a domain name and performs a DNS lookup
    def dns_lookup(self, domain):
        try:
            ip_address = socket.gethostbyname(domain)
            return ip_address
        except socket.gaierror:
            return None
        
    # Checks if a website is reachable
    def website_test(self, url):
        timeout = 10  # seconds
        req = urllib.request.Request(
            url, 
            headers={'User-Agent': 'Mozilla/5.0'}
        )
        
        try:
            # returns status code 200 if successful
            response = urllib.request.urlopen(req, timeout=timeout)
            return response.status
        
        # returns the HTTP error code if the server rejected the request
        except urllib.error.HTTPError as error:
            return error # for just '404' or '500', use error.code
        
        # returns the URL error code if the website is not reachable
        except urllib.error.URLError as error:
            return error.reason
        
    # Tests if commonly used network ports are open
    def port_test(self, host):
        ip_address = self.dns_lookup(host)
        if not ip_address:
            return False
        
        open_ports = []
        
        common_ports = [80, 443, 21, 22, 25, 110, 143, 53, 123]  # Commonly used ports
        
        for port in common_ports:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(1)
            try:
                if s.connect_ex((ip_address, port)) == 0:
                    open_ports.append(port)
            except (socket.timeout, socket.error):
                pass

        return open_ports

        s.close()
        
    # Measures basic internet download speed only
    #def speed_test():