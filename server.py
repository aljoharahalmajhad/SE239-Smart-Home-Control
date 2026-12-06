
import socket
import threading

# Import device management functions from devices.py.
from devices import get_status, control_device

# Localhost allows clients on the same computer to connect.
HOST = "127.0.0.1"

# Port number used for communication.
PORT = 5091

# Dictionary storing logged-in usernames and their sockets.
clients = {}

# Protects the shared clients dictionary from race conditions.
clients_lock = threading.Lock()


# Sends a complete message to a connected client.
def send_message(connection, message):

    # Add a newline to identify the end of each message.
    # Encode converts the string into bytes for transmission.
    # sendall ensures all message bytes are sent.
    connection.sendall((message + "\n").encode("utf-8"))


# Handles communication with one connected client.
# Each client runs this function in a separate thread.
def handle_client(connection, address):

    # The client has not logged in yet.
    username = None

    try:

        # Automatically closes the socket when finished.
        with connection:

            # Converts the socket into a readable file-like object.
            # Allows messages to be read line by line.
            with connection.makefile("r", encoding="utf-8") as reader:

                # Send a welcome message after connection.
                send_message(connection,
                             "WELCOME Smart Home Server")

                # Continuously receive messages from the client.
                for line in reader:

                    # Remove unnecessary whitespace.
                    command = line.strip()

                    # Separate the command into individual words.
                    parts = command.split()

                    # Reject empty commands.
                    if not parts:
                        send_message(connection,
                                     "ERROR Empty command")
                        continue

                    # Identify the requested operation.
                    action = parts[0].upper()

                    # ---------------- LOGIN ----------------

                    # Require login before using other features.
                    if username is None:

                        # LOGIN must contain exactly two words.
                        if action != "LOGIN" or len(parts) != 2:
                            send_message(connection,
                                         "ERROR Use LOGIN <username>")
                            continue

                        proposed = parts[1]

                        # Lock the dictionary while checking
                        # and registering a username.
                        with clients_lock:

                            # Prevent duplicate usernames.
                            if proposed in clients:
                                accepted = False

                            else:
                                clients[proposed] = connection
                                accepted = True
                                count = len(clients)

                        # Reject an already registered username.
                        if not accepted:
                            send_message(connection,
                                         "ERROR Username already in use")
                            continue

                        # Store the successfully registered username.
                        username = proposed

                        # Display login information on the server.
                        print(f"LOGIN {username}")
                        print(f"Active clients: {count}")

                        # Confirm successful login.
                        send_message(connection,
                                     f"OK Logged in as {username}")
                        continue

                    # ---------------- PING ----------------

                    # Tests whether communication is working.
                    if action == "PING" and len(parts) == 1:

                        send_message(connection,
                                     "PONG Smart Home Server is running")

                    # ---------------- LIST ----------------

                    # Returns all currently logged-in users.
                    elif action == "LIST" and len(parts) == 1:

                        # Safely access the shared dictionary.
                        with clients_lock:
                            names = sorted(clients.keys())

                        send_message(connection,
                                     "USERS " + ", ".join(names))

                    # ---------------- STATUS ----------------

                    # Returns the current states of all devices.
                    elif action == "STATUS" and len(parts) == 1:

                        send_message(connection, get_status())

                    # ---------------- SET ----------------

                    # Changes the state of a smart-home device.
                    elif action == "SET":

                        # A SET command requires three words:
                        # SET, device name, and requested action.
                        if len(parts) != 3:
                            send_message(connection,
                                         "ERROR Use SET <device> <action>")
                            continue

                        device = parts[1]
                        state = parts[2]

                        # Call the device management function.
                        result = control_device(device, state)

                        # Log the operation on the server.
                        print(f"{username}: {command} -> {result}")

                        # Send confirmation or an error to the client.
                        send_message(connection, result)

                    # ---------------- QUIT ----------------

                    # Allows the client to disconnect normally.
                    elif action == "QUIT" and len(parts) == 1:

                        send_message(connection, "BYE")

                        # Exit the client communication loop.
                        break

                    # ---------------- INVALID COMMAND ----------------

                    # Reject unsupported commands without crashing.
                    else:
                        send_message(connection,
                                     "ERROR Invalid command")

    # Handle network errors and invalid text encoding.
    except (OSError, UnicodeError) as error:
        print(f"Connection error from {address}: {error}")

    # Executes whether the client disconnects normally
    # or unexpectedly.
    finally:

        if username is not None:

            # Safely remove the disconnected client.
            with clients_lock:
                clients.pop(username, None)
                count = len(clients)

            print(f"DISCONNECT {username}")
            print(f"Active clients: {count}")


# Main function responsible for starting the server.
def main():

    # AF_INET specifies IPv4 addressing.
    # SOCK_STREAM specifies TCP communication.
    with socket.socket(socket.AF_INET,
                       socket.SOCK_STREAM) as server:

        # Allows the server to reuse its address after restarting.
        server.setsockopt(socket.SOL_SOCKET,
                          socket.SO_REUSEADDR, 1)

        # Associate the server socket with an IP address and port.
        server.bind((HOST, PORT))

        # Put the server into listening mode.
        server.listen()

        print("=" * 45)
        print("SMART HOME CONTROL SERVER")
        print(f"Listening on {HOST}:{PORT}")
        print("=" * 45)

        try:

            # Keep accepting new client connections.
            while True:

                # accept() blocks until a client connects.
                # Returns a new communication socket and client address.
                connection, address = server.accept()

                print(f"New connection from {address}")

                # Create a separate thread for each connected client.
                # This allows multiple clients to communicate
                # with the server simultaneously.
                thread = threading.Thread(
                    target=handle_client,
                    args=(connection, address),
                    daemon=True
                )

                # Start executing the client-handling function.
                thread.start()

        # Allows the server to stop using Ctrl+C.
        except KeyboardInterrupt:
            print("\nServer stopped.")


# Execute main() when this file is run directly.
if __name__ == "__main__":
    main()
