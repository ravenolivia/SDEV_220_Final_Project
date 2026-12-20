import socket
import subprocess
import platform
import time
from unittest import result
import urllib.request
import urllib.error
import statistics

# Performs various network diagnostic tests    
class NetworkTester:
    def __init__(self):
        # Ping count
        self.ping_count = 4
        # Setting the default host for ping tests to Google's public DNS server
        self.host = "8.8.8.8"
    
    # Perform a ping test to check connectivity to a host
    def ping_test(self, host):
        # Determine the appropriate ping command parameter based on the OS
        if platform.system().lower() == "windows":
            param = "-n"
        else:
            param = "-c"

        command = ["ping", param, str(self.ping_count), host]
        
        timeout = 10 #seconds
        
        # Execute the ping command and check if the host is reachable
        try:
            result = subprocess.run(
                command,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                timeout=timeout,
            )
            
            reachable = result.returncode == 0
            
        # Host is considered unreachable if an exception occurs
        except (subprocess.SubprocessError, OSError):
            reachable = False
        
        return {
            "host": host,
            "reachable": reachable
        }

    # Accepts a domain name and performs a DNS lookup to return the resolved IP address
    def dns_lookup(self, domain):
        try:
            resolved_ip = socket.gethostbyname(domain)
            result = resolved_ip

        # Return None if DNS lookup fails
        except socket.gaierror:
            result = None

        return {
            "domain": domain,
            "resolved_ip": result
        }
    
    # Checks if a website is reachable
    def website_test(self, target_url):
        timeout = 10  # seconds
        
        req = urllib.request.Request(
            target_url, 
            headers={'User-Agent': 'Mozilla/5.0'} # Set a custom User-Agent to mimic a browser request
        )
        
        try:
            # returns status code 200 if successful
            with urllib.request.urlopen(req, timeout=timeout) as response:
                status = response.status
        
        # returns the HTTP error code if the server rejected the request
        except urllib.error.HTTPError as error:
            status = error.code
        
        # returns the URL error code if the website is not reachable
        except urllib.error.URLError as error:
            status = error.reason
        
        return {
            "target_url": target_url,
            "status": status
        }
    
    # Tests if commonly used network ports are open
    def port_test(self, host):
        dns_info = self.dns_lookup(host)
        
        resolved_ip = dns_info["resolved_ip"]
        
        # If DNS lookup fails, there are no open ports to check
        if not resolved_ip:
            open_ports = []
        
        else:
            open_ports = []
        
            test_ports = [80, 443, 21, 22, 25, 110, 143, 53, 123]  # Commonly used ports
            
            # Iterate through the list of commonly used ports and check if they are open
            for port in test_ports:
                with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                    s.settimeout(1)
                    
                    # If able to connect to port, append it to the list of open ports
                    try:
                        if s.connect_ex((resolved_ip, port)) == 0:
                            open_ports.append(port)
                    
                    # Continue to the next port if an exception occurs
                    except (socket.timeout, socket.error):
                        pass
                    
        return {
            "host": host,
            "open_ports": open_ports
        }
        
    # Measures basic internet download speed only
    def speed_test(self):
        # URL of a large file to download for measuring internet speed
        download_file = "https://proof.ovh.us/files/100Mb.dat"
        
        download_speeds = []
        
        try:
            for attempt in range(3):  # Try up to 3 times
                
                with urllib.request.urlopen(download_file, timeout=60) as download_test:
    
                    start_time = time.perf_counter()
                    total_bytes = 0
                
                    while True:
                        chunk = download_test.read(1024 * 1024)  # Read in 1 MB chunks
                    
                        # Break the loop if no more data is available
                        if not chunk:
                            break
                    
                        total_bytes += len(chunk)
            
                    elapsed_seconds = time.perf_counter() - start_time
                
                    download_speed_mbps = (total_bytes * 8) / elapsed_seconds / 1000000 # calculates mbps
                
                    download_speeds.append(download_speed_mbps)
            
            # Calculating the median speed accounts for outliers and provides a more accurate download speed measurement
            median_speed = statistics.median(download_speeds)
            
            result = {
                "median_speed": median_speed,
                "download_speeds": download_speeds
            }
        
        # If an error occurs during the speed test, return None
        except (urllib.error.URLError, socket.timeout):
            result = None
            
        return {
            "result": result
        }