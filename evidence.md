# Deliverable 2 — Evidence Notes

**Course:** SE239 Network Programming  
**Topic:** 2.9 Simple Smart-Home Control  
**Team members:** Seham Alattar, Hala Almadi, Moudhi Aljabr, Aljoharah Almajhad  
**Git repository:** https://github.com/sihamalattar/SE239-Smart-Home-Control

## Integration fix before testing
`server.py` failed to start with an `IndentationError` (line 53, the `except` clause was indented with 3 spaces instead of 4). Fixed in pull request #1. All evidence below was captured with this fix applied.

## Week 6 — First connection working
**Test:** Start `server.py`, run `client.py`, log in, send `PING`.

**Expected:** Server accepts the connection, client receives `OK Logged in as ...` and `PONG Smart Home Server is running`.

**Actual result:** Passed. The server printed `CONNECTED` and `LOGIN aljoharah ...; active clients: 1`. The client received `OK Logged in as aljoharah`, then `PONG Smart Home Server is running` after `PING`.

**Screenshot:**

![Week 6: server and client exchanging PING/PONG](week6_ping.jpg)

> Note: the Week 6 and Week 8 screenshots were captured on the milestone version of the server. The final server prints `New connection from ...`, `LOGIN <name>` and `Active clients: <n>` instead of `CONNECTED ...`.

## Week 8 — Three simultaneous clients and login
**Test:** Keep three separate client terminals connected with different usernames, then send `LIST` from one client.

**Expected:** All three clients log in successfully, server remains active, and `LIST` shows all three usernames.

**Actual result:** Passed. Three clients (aljoharah, seham, hala) logged in at the same time and the server reported `active clients: 3`. `LIST` sent from the hala client returned `USERS aljoharah, hala, seham`.

**Screenshots:**

![Week 8: server and three clients logged in together](week8_three_clients.jpg)

![Week 8: LIST showing all three usernames](week8_list.jpg)

## Team contributions
- Seham Alattar — Server setup — [commit link]
- Hala Almadi — Client and login — [commit link]
- Moudhi Aljabr — Concurrent client handling — [commit link]
- Aljoharah Almajhad — Testing, documentation, integration (server start-up fix, test runs, evidence) — https://github.com/sihamalattar/SE239-Smart-Home-Control/pull/1

---

# Final Project — Additional Evidence

All final tests were run on macOS with Python 3, using the final code (`server.py`, `client.py`, `devices.py`).
The server ran in one VS Code terminal and three clients ran in separate terminals with the usernames
**aljoharah**, **seham** and **hala**.

## Week 10 — Core Smart-Home Features

**Test:** Connect three clients and use the smart-home
menu to control the light, fan, and door lock.

**Expected:** The server updates the requested device
state and returns a confirmation to the client.

**Actual result:** Passed. All three clients logged in (`Active clients: 3`). From the aljoharah client, option 2 returned `OK LIGHT is now ON`, option 4 returned `OK FAN is now ON` and option 7 returned `OK DOOR is now UNLOCKED`. The server logged each change, e.g. `aljoharah: SET LIGHT ON -> OK LIGHT is now ON`.

**Screenshot:**

![Week 10: Smart-home device control](week10_device_control.jpg)

### Shared Device States

**Test:** Change a device state from one client and
request the current device status from another client.

**Expected:** Both clients receive consistent device
states because the server maintains shared data.

**Actual result:** Passed. After aljoharah changed the devices, the seham and hala clients both selected option 1 (STATUS) and both received `LIGHT: ON | FAN: ON | DOOR: UNLOCKED`, the same state set by aljoharah.

**Screenshot:**

![Week 10: Shared device states](week10_shared_status.jpg)

## Week 12 — Reliability and Error Handling

### Invalid Commands

**Test:** Send an invalid command using the custom
command option.

**Expected:** The server returns an error message
without crashing.

**Actual result:** Passed. From the hala client (option 10), `HELLO` returned `ERROR Invalid command`. The server kept running and all clients stayed connected.

**Screenshots:**

![Week 12: Invalid command handling](week12_invalid_command.jpg)

![Week 12: Invalid device and invalid actions](week12_invalid_command_2.jpg)

### Invalid Device

**Test:** Send `SET TV ON`.

**Expected:** The server returns `ERROR Device not found`.

**Actual result:** Passed. `SET TV ON` returned `ERROR Device not found`.

### Invalid Device Action

**Test:** Send `SET LIGHT LOCK` and `SET DOOR ON`.

**Expected:** The server rejects actions that do not match the device.

**Actual result:** Passed. `SET LIGHT LOCK` returned `ERROR Device supports ON or OFF` and `SET DOOR ON` returned `ERROR Door supports LOCK or UNLOCK`. The server logged all three rejected commands.

### Duplicate Username

**Test:** While aljoharah is logged in, start a new client and try to log in as `aljoharah`.

**Expected:** The login is rejected and the client can try another name.

**Actual result:** Passed. The server returned `ERROR Username already in use`. The client then logged in as `hala` and received `OK Logged in as hala` (`Active clients: 3`).

**Screenshot:**

![Week 12: Duplicate username rejected](week12_duplicate_username.jpg)

### Clean Disconnection

**Test:** Disconnect one client using the QUIT option.

**Expected:** The server removes the disconnected
client while the remaining clients continue working.

**Actual result:** Passed. The hala client selected option 0 and received `BYE`. The server printed `DISCONNECT hala` and `Active clients: 2`, and the other clients kept working.

### Unexpected Disconnection

**Test:** Close one client terminal without using QUIT.

**Expected:** The server handles the disconnection,
removes the client, and continues serving other clients.

**Actual result:** Passed. The seham client was stopped with Ctrl+C without sending QUIT. The server printed `DISCONNECT seham` and `Active clients: 2`. The aljoharah client then sent LIST and received `USERS aljoharah, hala` (seham removed), and PING still returned `PONG Smart Home Server is running`.

**Screenshot:**

![Week 12: Client disconnection](week12_disconnect.jpg)

## Week 13 — Feature Freeze

The final implementation includes:

- TCP client-server communication.
- Concurrent client handling using threading.
- Username login and duplicate username prevention.
- Connected-user tracking.
- Smart-home device status monitoring.
- Light and fan ON/OFF controls.
- Door locking and unlocking.
- Shared device states protected by threading locks.
- Invalid command handling.
- Clean and unexpected client disconnection.
- Interactive client menu.

## Week 14 — Final Testing

| Test | Expected Result | Actual Result |
|---|---|---|
| TCP connection | Client connects successfully | Passed — `WELCOME Smart Home Server` |
| PING command | Server returns PONG | Passed — `PONG Smart Home Server is running` |
| Three simultaneous clients | All clients remain connected | Passed — `Active clients: 3` |
| Username login | Login succeeds | Passed — `OK Logged in as <name>` |
| Duplicate username | Login rejected | Passed — `ERROR Username already in use` |
| LIST command | Displays connected users | Passed — `USERS aljoharah, hala` |
| Light ON/OFF | Light state changes correctly | Passed — `OK LIGHT is now ON` |
| Fan ON/OFF | Fan state changes correctly | Passed — `OK FAN is now ON` |
| Door LOCK/UNLOCK | Door state changes correctly | Passed — `OK DOOR is now UNLOCKED` |
| STATUS command | Displays all device states | Passed — `LIGHT: ON \| FAN: ON \| DOOR: UNLOCKED` |
| Shared device states | All clients see consistent states | Passed — same STATUS on seham and hala |
| Invalid command | Server returns an error | Passed — `ERROR Invalid command` |
| Invalid device | Server returns an error | Passed — `ERROR Device not found` |
| Invalid device action | Server returns an error | Passed — `ERROR Device supports ON or OFF` / `ERROR Door supports LOCK or UNLOCK` |
| Clean disconnection | Server continues running | Passed — `BYE`, `DISCONNECT hala` |
| Unexpected disconnection | Server continues running | Passed — `DISCONNECT seham`, other clients still served |

### Wireshark Capture

**Interface:** Loopback (lo0)

**Protocol:** TCP

**Port:** 5091

**Display filter:** `tcp.port == 5091`

**Purpose:** Verify that commands and responses are
transmitted between the server and clients using TCP.

**Observation:** With the filter applied, Wireshark showed only the project traffic (8 of 16 captured packets). All packets are TCP between `127.0.0.1` and `127.0.0.1`, between the client port (52690) and the server port (5091). Each command appears as a `[PSH, ACK]` packet carrying data from the client to port 5091, followed by an `[ACK]`, then a `[PSH, ACK]` reply from port 5091 back to the client and a final `[ACK]`. Using *Follow → TCP Stream* shows the messages in plain UTF-8 text: the client sent `STATUS` and the server replied `LIGHT: ON | FAN: ON | DOOR: UNLOCKED`; the client sent `PING` and the server replied `PONG Smart Home Server is running` (2 client packets, 2 server packets). This confirms the newline-terminated text protocol runs over TCP on port 5091.

**Screenshots:**

![Week 14: Wireshark TCP capture](week14_wireshark.jpg)

![Week 14: Follow TCP Stream showing commands and responses](week14_wireshark_stream.jpg)

## Final Team Contributions

| Member | Area | Python files | Commits |
|---|---|---|---|
| Seham Alattar | Project overview, client–server architecture, server setup and TCP communication | `server.py` — socket setup, connections and communication | [d936a3e](https://github.com/sihamalattar/SE239-Smart-Home-Control/commit/d936a3e), [b1e5593](https://github.com/sihamalattar/SE239-Smart-Home-Control/commit/b1e5593), [21b6067](https://github.com/sihamalattar/SE239-Smart-Home-Control/commit/21b6067) |
| Hala Almadi | Client connection, login, interactive menu and message protocol | `client.py` — client interaction and login | [3c25469](https://github.com/sihamalattar/SE239-Smart-Home-Control/commit/3c25469), [aa11092](https://github.com/sihamalattar/SE239-Smart-Home-Control/commit/aa11092) * |
| Moudhi Aljabr | Multithreading, synchronization, shared device states and device control | `devices.py` and the threading sections of `server.py` | [a9cd178](https://github.com/sihamalattar/SE239-Smart-Home-Control/commit/a9cd178), [f0dd42a](https://github.com/sihamalattar/SE239-Smart-Home-Control/commit/f0dd42a) * |
| Aljoharah Almajhad | Reliability, testing, Wireshark analysis and documentation | `test_bad_input.py` and the error-handling sections of the server and client | [70c4d2c](https://github.com/sihamalattar/SE239-Smart-Home-Control/commit/70c4d2c), [cbc21ba](https://github.com/sihamalattar/SE239-Smart-Home-Control/commit/cbc21ba), [1ff4d77](https://github.com/sihamalattar/SE239-Smart-Home-Control/commit/1ff4d77) (pull request #1) and the final testing pull request |

\* These commits were pushed to the shared repository from Seham's GitHub account.

## Final Conclusion

All final system features were tested and passed. The server handled three simultaneous clients, enforced unique usernames, and kept device states shared and consistent across clients. Invalid commands, devices and actions were rejected with clear error messages without crashing the server, and both clean (QUIT) and unexpected disconnections were handled — the server removed the user and kept serving the remaining clients. The Wireshark capture confirmed that commands and responses are exchanged as plain-text messages over TCP on port 5091.
