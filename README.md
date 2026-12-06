
# SE239-Smart-Home-Control

## Project Information

- Course: SE239 Network Programming
- University: Alfaisal University
- Instructor: Dr. Ahmad Sawalmeh
- Topic: 2.9 Simple Smart-Home Control

## Project Description

A Python-based TCP client-server application that allows
multiple users to monitor and control simulated smart-home
devices.

The server maintains shared device states and uses
multithreading to handle multiple clients simultaneously.
No physical smart-home devices are required.

## Team

- Seham Alattar 202500091 — Server setup
- Hala Almadi 202501615 — Client and login
- Moudhi Aljabr 202402481 — Concurrent client handling
- Aljoharah Almajhad 202400938 — Testing, documentation, integration

## Features

- TCP client-server communication
- Multiple simultaneous clients
- Username login
- Duplicate username prevention
- Connected-user tracking
- Device status monitoring
- Light and fan ON/OFF controls
- Door locking and unlocking
- Shared device states
- Thread synchronization using locks
- Invalid command and device handling
- Clean and unexpected client disconnection
- Interactive client menu

## Project Files

- `server.py`: TCP server, client management, threading,
  login, command processing, and error handling.
- `client.py`: Client connection, login, interactive menu,
  and communication with the server.
- `devices.py`: Shared device states, device control,
  and synchronization.
- `evidence.md`: Milestone evidence, screenshots,
  test results, and Wireshark capture.
- `README.md`: Project documentation.

## Requirements

Python 3 (standard library only).
No `pip install` needed.

## Running the Project on macOS

Open four separate Terminal windows in the project folder.

Terminal 1:

```bash
python3 server.py
```

Terminals 2, 3, and 4:

```bash
python3 client.py
```

Enter a different username in each client.

Use the displayed menu to monitor and control devices,
view connected users, test the connection, and disconnect.

Keep three clients connected simultaneously to demonstrate
concurrent communication and shared device states.

The server binds to `127.0.0.1` on port `5091`, so all
terminals must run on the same computer.

If the port is occupied, change `PORT` in both `server.py`
and `client.py` to the same unused port.

## Message Format

Messages are UTF-8 text, one command per line
(`\n` terminated).

| Client message | Server response | Purpose |
|---|---|---|
| `LOGIN <username>` | `OK Logged in as ...` or `ERROR ...` | Join the system |
| `PING` | `PONG ...` | Test communication |
| `LIST` | `USERS ...` | Show logged-in clients |
| `STATUS` | Current device states | Monitor devices |
| `SET LIGHT ON` | `OK LIGHT is now ON` | Turn light on |
| `SET LIGHT OFF` | `OK LIGHT is now OFF` | Turn light off |
| `SET FAN ON` | `OK FAN is now ON` | Turn fan on |
| `SET FAN OFF` | `OK FAN is now OFF` | Turn fan off |
| `SET DOOR LOCK` | `OK DOOR is now LOCKED` | Lock door |
| `SET DOOR UNLOCK` | `OK DOOR is now UNLOCKED` | Unlock door |
| `QUIT` | `BYE` | Disconnect cleanly |
| Invalid input | `ERROR ...` | Reject invalid commands |

## Concurrency

The server creates one thread for each connected client,
allowing multiple clients to communicate simultaneously.

Threading locks protect the shared connected-user dictionary
and device states, preventing race conditions.

## Reliability

The system includes mechanisms for handling:

- Invalid commands
- Invalid device names
- Invalid device actions
- Duplicate usernames
- Network errors
- Unexpected client disconnections

The server removes disconnected users and continues
serving the remaining clients.

## Project Milestones

| Week | Milestone |
|---|---|
| 6 | First TCP connection and message exchange |
| 8 | Multiple simultaneous clients and login |
| 10 | Smart-home device control |
| 12 | Reliability and error handling |
| 13 | Feature freeze |
| 14 | Final testing and Wireshark capture |
| 15 | Final report and recorded demonstration |

## Testing and Evidence

Testing covers:

- Single-client communication
- Three simultaneous client connections
- Username login
- Duplicate username prevention
- Device control
- Shared device states
- Invalid commands
- Clean and unexpected disconnections
- TCP traffic analysis using Wireshark

Actual test results and screenshots are documented
in [evidence.md](evidence.md).

## Git Workflow

Each team member contributes to the shared repository
through their own GitHub account.

Changes are reviewed and integrated before final testing.

- `gui_client.py`: Graphical client using Tkinter,
  with device controls, login, status monitoring,
  and background-threaded network communication.

## Limitations

- Devices are simulated rather than physical.
- Login uses usernames without passwords.
- Device states are stored in memory and reset when
  the server restarts.
- Clients retrieve updated device states using STATUS.
- The default configuration supports local connections.

## Future Improvements

- Password-based authentication.
- Graphical user interface.
- Persistent device state storage.
- Automatic device status notifications.
- Integration with physical smart-home devices.
- Encrypted client-server communication.

## Tools and Libraries

- Python 3
- Python socket module
- Python threading module
- Git and GitHub
- Wireshark

## AI Usage

ChatGPT was used to assist with implementation and
technical explanations. The team is responsible for
reviewing, testing, and understanding the submitted code.
