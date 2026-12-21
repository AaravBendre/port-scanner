# Port Scanner

A multithreaded TCP port scanner written in Python. It checks a host for open ports in a range you choose and reports each open port with its common service name.

## Demo
```
$ python scanner.py 127.0.0.1 -p 1-1024
[output]
```

Scanned [N] ports in [X] seconds with [W] threads. The same scan took [Y] seconds single-threaded.

## Features
- Scans a custom port range and timeout from the command line
- Multithreaded, [N] times faster than a sequential scan in my tests
- Looks up the common service name for each open port
- Prints a summary: ports scanned, ports open, time taken

## Installation
```
git clone https://github.com/[your-username]/port-scanner.git
cd port-scanner
```
Requires Python [3.x]. No third-party packages.

## Usage
```
python scanner.py <host> -p <start>-<end> [-t <timeout>]
```
Note*: try python3 if an error occurs with just python

| Option | What it does | Example |
|---|---|---|
| `host` | Machine to scan | `127.0.0.1` |
| `-p` | Port range to scan | `-p 1-1024` |
| `-t` | Seconds to wait per port | `-t 0.5` |

## What I learned and limitations
- **Learned:** [For example: how threads cut the scan from X to Y seconds, and how a socket timeout stops closed ports from hanging the scan.]
- **Bug I hit:** [An example I ran into and how I fixed it.]
- **Limitations:** TCP connect scans only. It does not scan UDP, and it is easy for a firewall or intrusion detection system to spot. Results for a host behind a firewall may be incomplete.
- **Next:** [One real improvement, such as banner grabbing or saving results to a file.]

## Legal and ethics
Only run this on systems you own or have written permission to test. Scanning other people's systems without permission may be illegal.

## License
MIT. See `LICENSE`.
