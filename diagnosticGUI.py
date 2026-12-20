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
        
        # Diagnostic test selections
        self.ping_var = tk.BooleanVar(value=True)
        self.dns_var = tk.BooleanVar(value=True)
        self.website_var = tk.BooleanVar(value=True)
        self.port_var = tk.BooleanVar(value=True)
        self.speed_var = tk.BooleanVar(value=False)
        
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
        input_frame = tk.Frame(self.root, bg="#101820")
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
            "width": 30
        }

        # Host input
        tk.Label(
            input_frame,
            text="Ping Host:",
            **label_options
        ).grid(row=0, column=0, sticky="w", padx=5, pady=5)

        tk.Entry(
            input_frame,
            textvariable=self.host_var,
            **entry_options
        ).grid(row=0, column=1, padx=5, pady=5)

        # Domain input
        tk.Label(
            input_frame,
            text="Domain:",
            **label_options
        ).grid(row=1, column=0, sticky="w", padx=5, pady=5)

        tk.Entry(
            input_frame,
            textvariable=self.domain_var,
            **entry_options
        ).grid(row=1, column=1, padx=5, pady=5)

        # Website input
        tk.Label(
            input_frame,
            text="Website URL:",
            **label_options
        ).grid(row=2, column=0, sticky="w", padx=5, pady=5)

        tk.Entry(
            input_frame,
            textvariable=self.url_var,
            **entry_options
        ).grid(row=2, column=1, padx=5, pady=5)

        # Diagnostic test selection section
        test_frame = tk.LabelFrame(
            self.root,
            text=" SELECT DIAGNOSTIC TESTS ",
            font=("Courier New", 10, "bold"),
            bg="#101820",
            fg="#39FF14",
            padx=15,
            pady=10
        )
        test_frame.pack(pady=10)

        check_options = {
            "font": ("Courier New", 10),
            "bg": "#101820",
            "fg": "#39FF14",
            "selectcolor": "#202B33",
            "activebackground": "#101820",
            "activeforeground": "#39FF14"
        }

        tk.Checkbutton(
            test_frame,
            text="Ping Test",
            variable=self.ping_var,
            **check_options
        ).grid(row=0, column=0, sticky="w", padx=10, pady=5)

        tk.Checkbutton(
            test_frame,
            text="DNS Lookup",
            variable=self.dns_var,
            **check_options
        ).grid(row=0, column=1, sticky="w", padx=10, pady=5)

        tk.Checkbutton(
            test_frame,
            text="Website Test",
            variable=self.website_var,
            **check_options
        ).grid(row=1, column=0, sticky="w", padx=10, pady=5)

        tk.Checkbutton(
            test_frame,
            text="Port Test",
            variable=self.port_var,
            **check_options
        ).grid(row=1, column=1, sticky="w", padx=10, pady=5)

        tk.Checkbutton(
            test_frame,
            text="Download Speed Test",
            variable=self.speed_var,
            **check_options
        ).grid(row=2, column=0, sticky="w", padx=10, pady=5)

        # Run diagnostic button
        run_button = tk.Button(
            self.root,
            text="RUN DIAGNOSTICS",
            command=self.run_diagnostic,
            font=("Courier New", 11, "bold"),
            bg="#39FF14",
            fg="#101820",
            activebackground="#2BCC10",
            padx=20,
            pady=5
        )
        run_button.pack(pady=10)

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
        
    # Executes diagnostic tests, calls appropriate functions, and collects results
    # Sends results to diagnosticReport for analysis and diagnosticHistory for storage    
    def run_diagnostic(self):
        # Check whether at least one test was selected
        if not any([
            self.ping_var.get(),
            self.dns_var.get(),
            self.website_var.get(),
            self.port_var.get(),
            self.speed_var.get()
        ]):
            self.status_label.config(
                text="STATUS: SELECT AT LEAST ONE TEST"
            )
            return

        # Clear results from the previous session
        self.results = {}

        self.status_label.config(text="STATUS: RUNNING DIAGNOSTICS...")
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

        # Run ping test
        if self.ping_var.get():
            try:
                self.results["ping_test"] = self.tester.ping_test(
                    self.host_var.get()
                )
            except Exception as error:
                self.results["ping_test"] = {"error": str(error)}

        # Run DNS lookup
        if self.dns_var.get():
            try:
                self.results["dns_lookup"] = self.tester.dns_lookup(
                    self.domain_var.get()
                )
            except Exception as error:
                self.results["dns_lookup"] = {"error": str(error)}

        # Run website test
        if self.website_var.get():
            try:
                self.results["website_test"] = self.tester.website_test(
                    self.url_var.get()
                )
            except Exception as error:
                self.results["website_test"] = {"error": str(error)}

        # Run port test
        if self.port_var.get():
            try:
                self.results["port_test"] = self.tester.port_test(
                    self.domain_var.get()
                )
            except Exception as error:
                self.results["port_test"] = {"error": str(error)}

        # Run download speed test
        if self.speed_var.get():
            try:
                self.results["speed_test"] = self.tester.speed_test()
            except Exception as error:
                self.results["speed_test"] = {
                    "result": None,
                    "error": str(error)
                }

        # Pass results to the report class
        self.report.analyze_results(self.results)
        self.report.generate_recommendations()

        # Display the completed report
        self.display_results()

        self.status_label.config(text="STATUS: DIAGNOSTICS COMPLETE")
        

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
        
if __name__ == "__main__":
    app = DiagnosticGUI()
    app.run()