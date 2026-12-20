import platform
import re
import socket
import subprocess

# Retrieves various network-related information
class NetworkInfo:
    # Initializes the network information attributes
    def __init__(self, timeout=5):
        self.hostname = None
        self.local_ip = None
        self.default_gateway = None
        # Timeout for network-related subprocess commands
        self.timeout = timeout

    # Retrieves the computer's hostname and IP address
    # Stores and returns the network information
    def get_network_info(self):
        # Attempt to determine the local IP address using a UDP socket
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
                s.settimeout(3)
                s.connect(("8.8.8.8", 80))
                self.local_ip = s.getsockname()[0]
        
        # Fallback to resolving hostname to determine the local IP address if the UDP socket method fails
        except OSError:
            try:
                self.local_ip = socket.gethostbyname(socket.gethostname())
            
            # If resolving the hostname fails, set the local IP to None
            except socket.gaierror:
                self.local_ip = None
        
        # Retrieve the computer's hostname using the platform module
        self.hostname = platform.node()
        
        return self.hostname, self.local_ip

    # For each OS, finds the default gateway IP address by searching through command output
    def get_default_gateway(self):
        # Determine the OS to use appropriate commands for retrieving default gateway
        operating_system = platform.system()

        if operating_system == "Windows":
            try:
                output = subprocess.check_output(
                    ["ipconfig"],
                    text=True,
                    timeout=self.timeout,
                    stderr=subprocess.DEVNULL,
                )
            # If retrieving the output of ipconfig fails, set output to an empty string
            except (subprocess.SubprocessError, OSError):
                output = ""
                
            # Search for the "Default Gateway" label in the ipconfig output
            gateway_label = re.search(
                r"Default Gateway[ .]*:", output, re.IGNORECASE
            )
            # If the "Default Gateway" label is found, obtain gateway IP address
            if gateway_label:
                gateway_section = output[gateway_label.end():]
                blank_line = re.search(r"\r?\n\s*\r?\n", gateway_section)
                
                # Finds the first blank line after the "Default Gateway" section to isolate gateway IP address
                if blank_line:
                    gateway_section = gateway_section[:blank_line.start()]
                
                # Search for an IP address pattern within the isolated gateway section
                match = re.search(
                    r"([0-9]{1,3}(?:\.[0-9]{1,3}){3})",
                    gateway_section,
                )
            
            # If no IP address is found in the gateway section, set match to None
            else:
                match = None

        elif operating_system == "Darwin": #macOS
            try:
                output = subprocess.check_output(
                    ["route", "-n", "get", "default"],
                    text=True,
                    timeout=self.timeout,
                    stderr=subprocess.DEVNULL,
                )
                
            except (subprocess.SubprocessError, OSError):
                output = ""
                
            match = re.search(r"gateway:\s*([\d.]+)", output, re.IGNORECASE)

        else:
            match = None

        # Store the found default gateway IP address in the instance variable and return it
        self.default_gateway = match.group(1) if match else None
        
        return self.default_gateway

    # Tests connectivity to the local router
    def test_gateway(self):
        # Retrieves the default gateway IP address before testing connectivity
        default_gateway = self.get_default_gateway()
        
        timeout = 5 # seconds

        # If the default gateway is not found, return False and None
        if not default_gateway:
            return False, None

        # Determines the appropriate ping flag based on the operating system
        if platform.system().lower() == "windows":
            ping_flag = "-n"
        else:
            ping_flag = "-c"
        
        # Constructs and runs the ping command to test connectivity to the default gateway
        command = ["ping", ping_flag, "1", default_gateway]

        try:
            result = subprocess.run(
                command,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                timeout=timeout,
            )
            
            # Checks if the ping command was successful by examining return code
            is_reachable = result.returncode == 0
            
        # Returns the result of the connectivity test along with default gateway IP address
        except (subprocess.SubprocessError, OSError):
            is_reachable = False

        return is_reachable, default_gateway
    
