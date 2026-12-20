from datetime import datetime
import platform
import stat
from turtle import st

# Analyzes network diagnostic results and generates troubleshooting recommendations
class DiagnosticReport:
    def __init__(self):
        # Dictionary containing diagnostic results
        self.results = {}
        # List containing troubleshooting recommendations
        self.recommendations = []
        # List containing informational messages
        self.findings = []
    
    # Evaluates the results from networkTester and networkInfo
    def analyze_results(self, results):
        self.results = results
        # Reset the findings list for the new analysis
        self.recommendations = []
        self.findings = []
        # Generates findings based on the new results
        #self.generate_recommendations()
    
    # Generates simple troubleshooting recommendations based on the analysis
    def generate_recommendations(self):
        # Check local network information
        network_info = self.results.get("network_info", {})
        
        if network_info and not network_info.get("local_ip"):
            self.recommendations.append(
                "Your computer could not identify a local IP address. "
                "Please check your network connection."
            )
            
        # Check default gateway
        gateway = self.results.get("gateway", {})
        
        if gateway:
            if gateway.get("reachable") is False:
                self.recommendations.append(
                    "Your router is not reachable. "
                    "Please check your network connection. "
                    "Your hardware (router and modem) may need to be restarted. "
                    "If the problem persists, contact your Internet Service Provider."
                )
            
        # Check ping results
        ping = self.results.get("ping_test", {})
        
        if ping:
            if ping.get("reachable") is False:
                self.recommendations.append(
                    "Ping tests to external servers are failing. "
                    "Please check your network connection and firewall settings."
                )
            else:
                self.findings.append(
                    "Ping tests to external servers are successful. "
                    "No issues detected with external connectivity."
                )
            
        # Check DNS results
        dns = self.results.get("dns_lookup", {})

        if dns:
            if not dns.get("resolved_ip"):
                self.recommendations.append(
                    "DNS lookup tests are failing. "
                    "Your computer could not resolve the domain name into an IP address. "
                    "Please check your network connection and DNS settings."
                )
            
                if platform.system().lower() == "windows":
                    self.recommendations.append(
                        "You can try flushing your DNS cache by running " 
                        "'ipconfig /flushdns' in the Command Prompt."
                    )
                else:
                    self.recommendations.append(
                        "Look up the appropriate terminal command to flush your "
                        "DNS cache for your current macOS version."
                    )
            else:
                self.findings.append(
                    "DNS lookup tests are successful. "
                    "No issues detected with DNS resolution."
                )
                
        # Check website connectivity
        website = self.results.get("website_test")

        if website:
            status = website.get("status")
            
            if isinstance(status, int):
                
                if 200 <= status < 300:
                    self.findings.append(
                        f"(HTTP {status}) Website connection successful."
                    )
                elif 300 <= status < 400:
                    self.findings.append(
                        f"(HTTP {status}) Website returned a redirect "
                        "The server responded and redirected the request."
                    )
                elif 400 <= status < 500:
                    self.recommendations.append(
                        f"(HTTP {status}) Website returned a client error. "
                        "The server did respond, but the request was not accepted. "
                        "Please check the website URL, firewall settings, or VPN connection. "
                        "If the problem persists, try accessing the website from a "
                        "private browser window, or a different device/network."
                    )
                    
                elif 500 <= status < 600:
                    self.recommendations.append(
                    f"(HTTP {status}) Website returned a server error. "
                    "Try to reload the page in one minute, check the website URL, "
                    "try accessing the website from a private browser window or from "
                    "your phone, and/or clear your browser cache and cookies."
                )
                else:
                    self.recommendations.append(
                        f"(HTTP {status}) Website returned an unexpected status code. "
                        "Please check the website URL, firewall settings, or VPN connection. "
                        "If the problem persists, try accessing the website from a "
                        "private browser window, or a different device/network."
                    )
            
            elif status is not None:
                self.recommendations.append(
                    f"(HTTP {status}) Website test encountered an error: {status}. "
                    "Check your internet connection and try again."
                )
            
        # Check port connectivity
        port = self.results.get("port_test")

        if port: 
            open_ports = port.get("open_ports", [])
            
            if open_ports:
                self.findings.append(
                    f"Open ports detected: {open_ports}. "
                    "The domain is receiving incoming connections on these ports."
                )
            else:
                self.recommendations.append(
                    f"No ports were found to be open. "
                    "Please check your network connection, firewall "
                    "settings, and router configuration. "
                    "This may not necessarily indicate a problem with your network, "
                    "but it is worth investigating further."
                )
            
        # Check download speed results
        speed_test = self.results.get("speed_test")

        if speed_test is not None:
            speed_data = speed_test.get("result")

            if speed_data is None:
                self.recommendations.append(
                    "The download speed test could not be completed successfully. "
                    "Ensure that your internet connection is active and try running "
                    "the speed test again."
                )
            else:
                median_speed = speed_data.get("median_speed")

                if median_speed is not None and median_speed < 25:  # Assuming 25 Mbps as a threshold for slow speed
                    self.recommendations.append(
                        f"Your median download speed is {median_speed} Mbps, "
                        "which is considered a slow or latent connection. "
                        "Please restart your router and try the speed test again. "
                        "If the issue persists, consider contacting your Internet "
                        "Service Provider for further assistance."
                    )
                elif median_speed is not None:
                    self.recommendations.append(
                        f"Your download is {median_speed} Mbps, "
                        "which should be sufficient for most online activities."
                    )
                
        return self.recommendations
    
    # Formats the diagnostic report for display
    def create_report(self):
        report = []
        report.append("=" * 45)
        report.append("NETWORK DIAGNOSTIC REPORT")
        report.append("=" * 45)
        
        # Display basic network information
        network_info = self.results.get("network_info", {})
        
        report.append("\nNETWORK INFORMATION")
        report.append("-" * 45)
        report.append(
            f"Hostname: {network_info.get('hostname', 'Unavailable')}"
        )
        report.append(
            f"Local IP: {network_info.get('local_ip', 'Unavailable')}"
        )
        
        # Display gateway information
        gateway = self.results.get("gateway", {})
        
        if gateway:
            report.append("\nDEFAULT GATEWAY")
            report.append("-" * 45)
            report.append(
                f"Gateway IP: {gateway.get('address', 'Unavailable')}"
            )
            report.append(
                f"Reachable: {'Yes' if gateway.get('reachable') else 'No'}"
            )
            
        # Display ping results
        ping = self.results.get("ping_test", {})

        if ping:
            report.append("\nPING TEST")
            report.append("-" * 45)
            report.append(f"Host: {ping.get('host', 'Unknown')}")
            report.append(
                f"Reachable: {'Yes' if ping.get('reachable') else 'No'}"
            )

        # Display DNS results
        dns = self.results.get("dns_lookup", {})

        if dns:
            report.append("\nDNS LOOKUP")
            report.append("-" * 45)
            report.append(f"Domain: {dns.get('domain', 'Unknown')}")
            report.append(
                f"Resolved IP: {dns.get('resolved_ip') or 'Unsuccessful'}"
            )

        # Display website results
        website = self.results.get("website_test", {})

        if website:
            report.append("\nWEBSITE TEST")
            report.append("-" * 45)
            report.append(
                f"URL: {website.get('target_url', 'Unknown')}"
            )
            report.append(
                f"Response Status: {website.get('status', 'Unavailable')}"
            )

        # Display port results
        ports = self.results.get("port_test", {})

        if ports:
            report.append("\nPORT TEST")
            report.append("-" * 45)
            report.append(f"Host: {ports.get('host', 'Unknown')}")

            open_ports = ports.get("open_ports", [])

            if open_ports:
                report.append(f"Open Ports: {open_ports}")
            else:
                report.append("Open Ports: None detected")

        # Display speed test results
        speed_test = self.results.get("speed_test", {})
        speed_data = speed_test.get("result") if speed_test else None

        if speed_test:
            report.append("\nDOWNLOAD SPEED TEST")
            report.append("-" * 45)

            if speed_data:
                speed = speed_data.get("median_speed")
                report.append(f"Median Download Speed: {speed:.2f} Mbps")
            else:
                report.append("Download speed test was unsuccessful.")

        # Display recommendations
        report.append("\nRECOMMENDATIONS")
        report.append("-" * 45)

        for recommendation in self.recommendations:
            report.append(f"- {recommendation}")
            
        for finding in self.findings:
            report.append(f"- {finding}")

        report.append("\n" + "=" * 45)
        report.append("             END OF REPORT")
        report.append("=" * 45)

        return "\n".join(report)
