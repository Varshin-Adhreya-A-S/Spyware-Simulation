# Spyware Simulation

**Offensive Cyber Security Project**

An educational Python project that demonstrates selected spyware behaviors through a client-server architecture. It combines local system-resource monitoring with a demonstration of keyboard-event collection and network transmission to illustrate the privacy and security risks associated with monitoring software.

The project is intended strictly for authorized cybersecurity education and controlled laboratory environments using test systems and non-sensitive input.

## Project Objectives

- Understand the client-server architecture used by monitoring software.
- Explore real-time system-resource monitoring using Python.
- Demonstrate how keyboard-event collection can expose sensitive information.
- Study TCP socket communication and multithreaded server design.
- Understand the importance of consent, endpoint security and network monitoring.

## Features

### Client

- Real-time CPU utilization and per-core usage monitoring.
- RAM utilization and total memory information.
- Disk partition utilization monitoring.
- Display of the five processes with the highest reported CPU usage.
- Battery status and charging information, where supported.
- Menu-driven command-line interface for selecting monitoring options.
- Configurable refresh interval and timestamped local system reports.
- Keyboard-event collection demonstration for authorized laboratory analysis.

### Server

- TCP-based client-server communication.
- Multithreaded handling of multiple client connections.
- IP-based identification of connected clients.
- Interactive selection of a connected client for observation.
- Separate, timestamped session logs for received keyboard-event data.
- Connection tracking and cleanup.

## Technologies Used

| Technology | Purpose |
| --- | --- |
| Python | Core programming language |
| socket | TCP network communication |
| psutil | System-resource and process monitoring |
| keyboard | Keyboard-event demonstration |
| threading | Concurrent client handling |
| os | Operating-system and file operations |
| time | Timestamps and monitoring intervals |

## System Architecture

```text
+---------------------------+        +---------------------------+
|          Client           |        |          Server           |
|---------------------------|        |---------------------------|
| System-resource monitor   |        | Connection management     |
| Command-line interface    |        | Multithreaded handling    |
| Keyboard-event demo       |------->| Event observation         |
| Local system report       |  TCP   | Session logs              |
+---------------------------+        +---------------------------+
```

The client displays system-resource statistics locally and writes them to a user-selected report file. Keyboard-event data is handled separately through the TCP connection. The server receives this event data and maintains session logs for connected clients. System-resource statistics are not transmitted to the server in the supplied implementation.

## Project Components

| Component | Description |
| --- | --- |
| Client program | Menu-driven system monitoring and keyboard-event demonstration. |
| Server program | Connection management, event observation and session logging. |
| System reports | Timestamped resource-utilization information stored locally. |
| Session logs | Per-client records of received event data. |

The project was also packaged into separate client and server executables, as described in the project overview. The packaging tool and build configuration are not included in the supplied source.

## Current Limitations

- The supplied client contains an invalid `socket.gethostname("localhost")` call, which prevents it from starting as written.
- The TCP communication does not implement authentication or encryption.
- TCP message boundaries are not explicitly defined, so a received chunk may contain multiple events or part of an event.
- Client tracking is based on IP addresses rather than unique authenticated identities.
- The client does not explicitly unregister its keyboard hook or close its socket during normal cleanup.
- System metrics and keyboard-library compatibility may vary across operating systems.
- The interface is command-line based rather than a graphical dashboard.

## Defensive Security Perspective

This project illustrates why organizations should monitor unexpected keyboard hooks, suspicious outbound network connections and unauthorized collection of input data. Endpoint detection tools, application allowlisting, least-privilege access, network segmentation and appropriate outbound traffic controls can help reduce the associated risks.

A safer classroom variant can replace global keyboard capture with synthetic events or input entered explicitly into a dedicated demonstration window.

## Learning Outcomes

- Python system programming and system-resource monitoring.
- TCP client-server architecture and socket programming.
- Concurrent programming using threads.
- File handling and timestamped report generation.
- Understanding spyware behavior, privacy risks and defensive countermeasures.

## Disclaimer

This project is intended exclusively for educational purposes and authorized cybersecurity research. Do not use it to monitor another person's device, collect credentials, capture private communications or obtain input without explicit informed consent. Use isolated test systems and synthetic or non-sensitive data. The supplied implementation is not suitable for production monitoring or deployment.
