# TCP Port Scanner

## Overview

This project is a Python-based TCP Port Scanner that scans a target host for open ports and identifies common services running on those ports.

## Features

* TCP Port Scanning
* Service Detection
* Multithreading
* Scan Result Logging
* Error Handling
* Execution Time Measurement

## Technologies Used

* Python
* Socket Programming
* Threading
* TCP/IP Networking

## Project Structure

PortScanner/

├── scanner.py

├── README.md

├── requirements.txt

└── results.txt

## How to Run

1. Open terminal in the project folder.

2. Run:

python scanner.py

3. Enter:

* Target Hostname or IP Address
* Start Port
* End Port

## Example

Target: scanme.nmap.org

Start Port: 20

End Port: 100

### Sample Output

[OPEN] Port 22 - ssh

[OPEN] Port 80 - http

Scan Complete!

Time Taken: 1.53 seconds

## Author
Dakshtanaya Sawant
