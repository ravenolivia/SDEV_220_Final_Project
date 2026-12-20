import tkinter as tk
from networkTester import NetworkTester
from networkInfo import NetworkInfo
from diagnosticReport import DiagnosticReport

# Creates and manages the graphical user interface for the network diagnostic tool
class DiagnosticGUI:
    def __init__(self):
        # Main Tkinter application window
        self.root = tk.Tk()
        self.root.title("Network Diagnostic Assistant")
        self.root.geometry("750x700")
        self.root.configure(bg="#101820")
        
        # Instance of networkTester
        self.tester = NetworkTester()
        # Instance of networkInfo
        self.network_info = NetworkInfo()
        # Instance of diagnosticReport, created when results are available
        self.report = DiagnosticReport()
        
        # Stores results from the current session
        self.results = None
        
        # Widget used to display diagnostic results
        self.results_display = None
        self.status_label = None
        
        # User input variables
        self.host_var = tk.StringVar(value="8.8.8.8")
        self.domain_var = tk.StringVar(value="google.com")
        self.url_var = tk.StringVar(value="https://www.google.com")
        
        # Stores input box references
        self.input_boxes = {}
        
    # Creates and initializes the GUI widgets
    def create_widgets(self):
        # Main title
        title = tk.Label(
            self.root,
            text="NETWORK DIAGNOSTIC ASSISTANT",
            font=("Courier New", 18, "bold"),
            bg="#101820",
            fg="#39FF14"
        )
        title.pack(pady=15)

        # Input section
        input_frame = tk.LabelFrame(
            self.root,
            text=" TEST INPUTS ",
            font=("Courier New", 10, "bold"),
            bg="#101820",
            fg="#39FF14",
            padx=15,
            pady=10
        )
        input_frame.pack(pady=10)

        label_options = {
            "font": ("Courier New", 10),
            "bg": "#101820",
            "fg": "#39FF14"
        }

        entry_options = {
            "font": ("Courier New", 10),
            "bg": "#202B33",
            "fg": "#FFFFFF",
            "insertbackground": "#39FF14",
            "width": 35,
            "highlightthickness": 2,
            "highlightbackground": "#202B33",
            "highlightcolor": "#39FF14"
        }

        # Ping Host input
        tk.Label(
            input_frame,
            text="Ping Host:",
            **label_options
        ).grid(row=0, column=0, sticky="w", padx=5, pady=5)

        self.input_boxes["ping"] = tk.Entry(
            input_frame,
            textvariable=self.host_var,
            **entry_options
        )
        self.input_boxes["ping"].grid(
            row=0, column=1, padx=5, pady=5
            )
        
        # Domain input
        tk.Label(
            input_frame,
            text="Domain:",
            **label_options
        ).grid(row=1, column=0, sticky="w", padx=5, pady=5)

        self.input_boxes["dns"] = tk.Entry(
            input_frame,
            textvariable=self.domain_var,
            **entry_options
        )
        self.input_boxes["dns"].grid(
            row=1, column=1, padx=5, pady=5
        )

        # Website input
        tk.Label(
            input_frame,
            text="Website URL:",
            **label_options
        ).grid(row=2, column=0, sticky="w", padx=5, pady=5)

        self.input_boxes["website"] = tk.Entry(
            input_frame,
            textvariable=self.url_var,
            **entry_options
        )
        self.input_boxes["website"].grid(
            row=2, column=1, padx=5, pady=5
        )

        # Diagnostic test buttons
        test_frame = tk.LabelFrame(
            self.root,
            text=" SELECT DIAGNOSTIC TEST ",
            font=("Courier New", 10, "bold"),
            bg="#101820",
            fg="#39FF14",
            padx=15,
            pady=10
        )
        test_frame.pack(pady=10)

        button_options = {
            "font": ("Courier New", 10, "bold"),
            "bg": "#202B33",
            "fg": "#39FF14",
            "activebackground": "#39FF14",
            "activeforeground": "#101820"
        }

        # Ping test button
        tk.Button(
            test_frame,
            text="RUN PING TEST",
            command=lambda: self.run_diagnostic("ping"),
            **button_options
        ).grid(row=0, column=0, padx=10, pady=5)

        # DNS lookup button
        tk.Button(
            test_frame,
            text="RUN DNS LOOKUP",
            command=lambda: self.run_diagnostic("dns"),
            **button_options
        ).grid(row=0, column=1, padx=10, pady=5)

        # Website test button
        tk.Button(
            test_frame,
            text="RUN WEBSITE TEST",
            command=lambda: self.run_diagnostic("website"),
            **button_options
        ).grid(row=1, column=0, padx=10, pady=5)

        # Port test button
        tk.Button(
            test_frame,
            text="RUN PORT TEST",
            command=lambda: self.run_diagnostic("port"),
            **button_options
        ).grid(row=1, column=1, padx=10, pady=5)

        # Download speed test button
        tk.Button(
            test_frame,
            text="RUN SPEED TEST",
            command=lambda: self.run_diagnostic("speed"),
            **button_options
        ).grid(row=2, column=0, columnspan=2, padx=10, pady=5)

        # Status label
        self.status_label = tk.Label(
            self.root,
            text="STATUS: READY",
            font=("Courier New", 10),
            bg="#101820",
            fg="#39FF14"
        )
        self.status_label.pack(pady=5)

        # Results display section
        results_frame = tk.LabelFrame(
            self.root,
            text=" DIAGNOSTIC RESULTS ",
            font=("Courier New", 10, "bold"),
            bg="#101820",
            fg="#39FF14",
            padx=10,
            pady=10
        )
        results_frame.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=10
        )

        scrollbar = tk.Scrollbar(results_frame)
        scrollbar.pack(side="right", fill="y")

        self.results_display = tk.Text(
            results_frame,
            font=("Courier New", 10),
            bg="#202B33",
            fg="#39FF14",
            insertbackground="#39FF14",
            wrap="word",
            yscrollcommand=scrollbar.set,
            state="disabled"
        )
        self.results_display.pack(
            fill="both",
            expand=True
        )

        scrollbar.config(command=self.results_display.yview)
        
    # Highlights the input box needed for specific test
    def highlight_input_box(self, test_name):
        
        # Reset all input box backgrounds to default
        for entry in self.input_boxes.values():
            entry.config(
                bg="#202B33",
                highlightbackground="#202B33",
            )
        # Highlight the specific input box for the test
        if test_name in self.input_boxes:
            selected_entry = self.input_boxes[test_name]
            
            selected_entry.config(
                bg="#263D2A",
                highlightbackground="#39FF14"
            )
            
            selected_entry.focus_set()
        
    # Executes diagnostic tests, calls appropriate functions, and collects results
    # Sends results to diagnosticReport for analysis and diagnosticHistory for storage    
    def run_diagnostic(self, test_name):
        # Execute the one selected test
        self.highlight_input_box(test_name)
        
        # Clear results from the previous session
        self.results = {}
        
        self.status_label.config(
            text=f"STATUS: RUNNING {test_name.upper()} TEST"
        )

        self.root.update_idletasks()

        # Gather basic network information
        try:
            hostname, local_ip = self.network_info.get_network_info()

            self.results["network_info"] = {
                "hostname": hostname,
                "local_ip": local_ip
            }

        except Exception as error:
            self.results["network_info"] = {
                "error": str(error)
            }

        # Test default gateway connectivity
        try:
            reachable, gateway = self.network_info.test_gateway()

            self.results["gateway"] = {
                "reachable": reachable,
                "address": gateway
            }

        except Exception as error:
            self.results["gateway"] = {
                "reachable": False,
                "address": None,
                "error": str(error)
            }

        try:
            # Run ping test
            if test_name == "ping":
                host = self.host_var.get().strip()
                
                if not host:
                    raise ValueError("Host cannot be empty.")
                
                self.results["ping_test"] = self.tester.ping_test(host)

            # Run DNS lookup
            elif test_name == "dns":
                domain = self.domain_var.get().strip()
                
                if not domain:
                    raise ValueError("Domain cannot be empty.")
                
                self.results["dns_lookup"] = self.tester.dns_lookup(domain)

            # Run website test
            elif test_name == "website":
                url = self.url_var.get().strip()
                
                if not url:
                    raise ValueError("URL cannot be empty.")
                
                self.results["website_test"] = self.tester.website_test(url)

            # Run port test
            elif test_name == "port":
                domain = self.domain_var.get().strip()
            
                if not domain:
                    raise ValueError("Domain cannot be empty.")
            
                self.results["port_test"] = self.tester.port_test(domain)

            # Run download speed test
            elif test_name == "speed":
                self.results["speed_test"] = self.tester.speed_test()
            
            else:
                raise ValueError(f"Unknown test name: {test_name}")
        
        except Exception as error:
            self.results["error"] = str(error)

        # Pass results to the report class
        self.report.analyze_results(self.results)
        self.report.generate_recommendations()

        # Display the completed report
        self.display_results()

        self.status_label.config(text="STATUS: DIAGNOSTIC COMPLETE")
        

    # Displays results of completed tests and troubleshooting recommendations
    def display_results(self):
        report_text = self.report.create_report()

        self.results_display.config(state="normal")
        self.results_display.delete("1.0", tk.END)
        self.results_display.insert(tk.END, report_text)
        self.results_display.config(state="disabled")
    
    # Runs the main application loop
    def run(self):
        self.create_widgets()
        self.root.mainloop()
        