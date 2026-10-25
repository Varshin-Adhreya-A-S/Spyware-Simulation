# Network Security Package: System Monitoring Client-Server

## Overview

This project implements a Python-based client-server application for system resource monitoring and remote data collection over a TCP connection.

The client collects system performance information, displays it in the terminal, and saves monitoring reports locally. The server accepts client connections, receives transmitted data, and stores received data in log files associated with client IP addresses.

## Features

### Client (`client.py`)

- **CPU Monitoring:** Displays overall CPU utilization and per-core usage.
- **Memory Monitoring:** Reports memory utilization, used memory, and total memory.
- **Disk Monitoring:** Displays disk partitions and their usage percentages.
- **Process Monitoring:** Lists up to five processes with the highest reported CPU usage.
- **Sensor Monitoring:** Displays battery percentage and charging status when supported.
- **Periodic Updates:** Refreshes monitoring information at a configurable interval.
- **Local Reports:** Saves collected system information to a user-specified file.
- **TCP Communication:** Connects to the server using TCP port `5000`.
- **Keyboard Event Transmission:** Sends keyboard key names to the server while the client is running. This feature must only be used with informed consent in an authorized test environment.

### Server (`server.py`)

- **TCP Server:** Listens for incoming connections on port `5000`.
- **Client Tracking:** Tracks connected clients by their IP addresses.
- **Data Logging:** Stores received data in text files named after client IP addresses.
- **Session Logging:** Records session start timestamps.
- **Client Monitoring:** Provides a terminal interface for selecting a connected client to monitor.
- **Concurrent Connections:** Uses Python threads to handle client connections.
- **Log Storage:** Saves received data in a user-configured directory.

## Technology Stack

- **Language:** Python
- **Networking:** TCP sockets
- **Concurrency:** Python threading
- **System Monitoring:** `psutil`
- **Keyboard Events:** `keyboard`
- **File Handling:** Python standard library
- **Operating Systems:** Intended for systems supported by the required Python libraries; platform-specific features may vary.

## Project Structure

```text
Network-Security-Package/
├── client.py
├── server.py
└── README.md
```

## Prerequisites

Install Python 3 and the required third-party packages on the machine running the client.

```bash
python -m pip install psutil keyboard
```

The server uses Python standard-library modules and does not require these third-party packages for its own code.

## Configuration

The server uses the following network settings:

```python
HOST = "0.0.0.0"
PORT = 5000
```

The client must connect to the server's reachable IP address on port `5000`. Configure the client host accordingly before running it. The server and client must be able to communicate over the network, and the server firewall must permit the required TCP traffic.

## How to Run

### 1. Start the server

On the machine designated as the server:

```bash
python server.py
```

When prompted:

1. Enter the directory where client logs should be stored.
2. Enter the monitoring interval in seconds.

The server then starts listening for client connections.

### 2. Start the client

On the client machine:

```bash
python client.py
```

The client prompts the user to:

1. Select monitoring categories:
   - `1` for CPU
   - `2` for Memory
   - `3` for Disk
   - `4` for Processes
   - `5` for Sensors
2. Enter the update interval in seconds.
3. Enter the full path and filename for the local monitoring report.

The client displays the selected monitoring information and saves it to the specified report file.

### 3. Monitor connected clients

When a client connects, the server records the received data in a log file named using the client's IP address, such as:

```text
logs/
├── 192.168.1.10.txt
└── 192.168.1.11.txt
```

The server's monitoring thread periodically displays connected client IP addresses and allows the operator to select a client for terminal output.

## Output and Logs

The application produces two kinds of output:

- **Client report:** A local text file containing timestamped system monitoring information.
- **Server log:** A text file per client IP address containing received data and session markers.

## Security Considerations

- Run the application only on systems and networks for which you have authorization.
- Obtain informed consent before collecting system information or transmitting keyboard events.
- Do not use keyboard event collection to capture passwords, private messages, or other sensitive input.
- The application uses raw TCP sockets and does not implement transport encryption or client authentication.
- Restrict access to port `5000` using firewall rules and use an isolated test network where appropriate.
- Validate client input and implement secure connection handling before deploying beyond a controlled lab.
- Log files may contain sensitive information and should have appropriate access permissions.

## Limitations

- The server uses client IP addresses as log filenames, so multiple sessions from the same IP share a log file.
- The implementation does not provide encrypted communication or authenticated clients.
- Sensor availability depends on the operating system and hardware.
- Keyboard monitoring and some system-monitoring features may require additional operating-system permissions.
- The client and server require compatible network configuration to communicate successfully.

## Future Improvements

- Add TLS encryption for client-server communication.
- Implement client authentication and access controls.
- Add structured logging and log rotation.
- Introduce connection timeouts and robust reconnection handling.
- Build a graphical dashboard for viewing monitoring data.
- Add configurable alert thresholds for CPU, memory, and disk utilization.

## Disclaimer

This project is intended for educational purposes, authorized system monitoring, and controlled network-security laboratory exercises. Users are responsible for obtaining appropriate authorization and consent before running it or collecting information from other systems.
