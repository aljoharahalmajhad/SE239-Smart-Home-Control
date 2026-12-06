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

## Week 10 — Core Smart-Home Features

**Test:** Connect three clients and use the smart-home
menu to control the light, fan, and door lock.

**Expected:** The server updates the requested device
state and returns a confirmation to the client.

**Actual result:** [Complete after testing]

**Screenshot:**

![Week 10: Smart-home device control](week10_device_control.jpg)

### Shared Device States

**Test:** Change a device state from one client and
request the current device status from another client.

**Expected:** Both clients receive consistent device
states because the server maintains shared data.

**Actual result:** [Complete after testing]

**Screenshot:**

![Week 10: Shared device states](week10_shared_status.jpg)

## Week 12 — Reliability and Error Handling

### Invalid Commands

**Test:** Send an invalid command using the custom
command option.

**Expected:** The server returns an error message
without crashing.

**Actual result:** [Complete after testing]

**Screenshot:**

![Week 12: Invalid command handling](week12_invalid_command.jpg)

### Invalid Device

**Test:** Send `SET TV ON`.

**Expected:** The server returns `ERROR Device not found`.

**Actual result:** [Complete after testing]

### Clean Disconnection

**Test:** Disconnect one client using the QUIT option.

**Expected:** The server removes the disconnected
client while the remaining clients continue working.

**Actual result:** [Complete after testing]

### Unexpected Disconnection

**Test:** Close one client terminal without using QUIT.

**Expected:** The server handles the disconnection,
removes the client, and continues serving other clients.

**Actual result:** [Complete after testing]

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
| TCP connection | Client connects successfully | Pending |
| PING command | Server returns PONG | Pending |
| Three simultaneous clients | All clients remain connected | Pending |
| Username login | Login succeeds | Pending |
| Duplicate username | Login rejected | Pending |
| LIST command | Displays connected users | Pending |
| Light ON/OFF | Light state changes correctly | Pending |
| Fan ON/OFF | Fan state changes correctly | Pending |
| Door LOCK/UNLOCK | Door state changes correctly | Pending |
| STATUS command | Displays all device states | Pending |
| Shared device states | All clients see consistent states | Pending |
| Invalid command | Server returns an error | Pending |
| Invalid device | Server returns an error | Pending |
| Invalid device action | Server returns an error | Pending |
| Clean disconnection | Server continues running | Pending |
| Unexpected disconnection | Server continues running | Pending |

### Wireshark Capture

**Interface:** Loopback (lo0)

**Protocol:** TCP

**Port:** 5091

**Display filter:** `tcp.port == 5091`

**Purpose:** Verify that commands and responses are
transmitted between the server and clients using TCP.

**Observation:** [Complete after capturing traffic]

**Screenshot:**

![Week 14: Wireshark TCP capture](week14_wireshark.jpg)

## Final Team Contributions

- Seham Alattar — [Final contribution and commit link]
- Hala Almadi — [Final contribution and commit link]
- Moudhi Aljabr — [Final contribution and commit link]
- Aljoharah Almajhad — [Final contribution and commit link]

## Final Conclusion

[Complete after verifying all final system features.]

