# Network Diagnostic Assistant

A Python application that performs basic network diagnostic tests to help users identify and troubleshoot common internet connectivity issues. The application uses a graphical user interface to run individual tests and generate diagnostic reports.

## Description

The Network Diagnostic Assistant is designed to help users investigate common network connectivity problems through a collection of simple diagnostic tools.

Users can select and run individual tests through a Tkinter graphical interface. Available tests include ping, DNS lookup, website connectivity, port connectivity, and download speed testing.

After a test is completed, the application generates a report displaying the results, informational findings, and troubleshooting recommendations when applicable.

## Requirements

- Python 3.10 or newer
- Tkinter (included with most standard Python installations)
- Uses only the Python standard library
- No additional third-party packages required

## Setup

Open a terminal in the folder that contains this README.

Create a virtual environment:

```powershell
python -m venv .venv
```

No additional packages are required. The project uses Python's standard library.

If you are using the provided `requirements.txt` file, run:

```powershell
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## How to run

Run the main GUI file from the project folder:

```powershell
.venv\Scripts\python.exe diagnosticGUI.py
```

Expected output:

The Network Diagnostic Assistant graphical interface should open in a new window. The user can select an individual diagnostic test and view the generated report in the results area.

## How to use

1. Launch the application using the command above.
2. Select the diagnostic test you want to perform.
3. Enter the required host, domain, or website URL in the appropriate input field.
4. Click the corresponding test button.
5. Review the diagnostic results and any troubleshooting recommendations displayed in the report area.

Available diagnostic tests:

- **Ping Test:** Checks whether a specified host is reachable.
- **DNS Lookup:** Attempts to resolve a domain name into an IP address.
- **Website Test:** Checks website connectivity and retrieves its HTTP response status.
- **Port Test:** Checks selected common TCP ports for open connections.
- **Download Speed Test:** Measures download speed using a test file and calculates

## Project structure

NetworkTester/
├── README.md
├── requirements.txt
├── diagnosticGUI.py
├── NetworkTester.py
├── NetworkInfo.py
└── diagnosticReport.py

## File paths

The project does not require external data files.

All Python modules are located in the main project folder:

- diagnosticGUI.py - Creates and manages the graphical user interface.

- NetworkTester.py - Contains the network diagnostic test functions.

- NetworkInfo.py - Retrieves local network information.

- diagnosticReport.py - Analyzes diagnostic results and generates reports.

- requirements.txt - Lists project dependencies.

The download speed test retrieves a test file from an external server using a URL defined in the Python code. An active internet connection is required for this test.

## Student information

- **Name:** Raven Blessinger

- **Course:** SDEV 220

- **Date:** December 20, 2026