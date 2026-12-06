
import socket

# Server IP address and port.
# These must match the values in server.py.
HOST = "127.0.0.1"
PORT = 5091


# Displays the available smart-home operations.
def show_menu():

    print("\n========== SMART HOME ==========")
    print("1. View device status")
    print("2. Turn light ON")
    print("3. Turn light OFF")
    print("4. Turn fan ON")
    print("5. Turn fan OFF")
    print("6. Lock door")
    print("7. Unlock door")
    print("8. View connected users")
    print("9. Test server connection")
    print("10. Send custom command")
    print("0. Disconnect")
    print("================================")


def main():

    # Maps menu options to commands understood by the server.
    commands = {
        "1": "STATUS",
        "2": "SET LIGHT ON",
        "3": "SET LIGHT OFF",
        "4": "SET FAN ON",
        "5": "SET FAN OFF",
        "6": "SET DOOR LOCK",
        "7": "SET DOOR UNLOCK",
        "8": "LIST",
        "9": "PING",
        "0": "QUIT"
    }

    try:

        # Establish a TCP connection with the server.
        # The connection attempt has a 10-second timeout.
        with socket.create_connection(
                (HOST, PORT), timeout=10) as connection:

            # Disable the timeout after connecting successfully.
            connection.settimeout(None)

            # Create a file-like reader to receive complete
            # newline-terminated messages from the server.
            with connection.makefile(
                    "r", encoding="utf-8") as reader:

                # Receive and display the server's welcome message.
                print(reader.readline().strip())

                # ---------------- LOGIN ----------------

                # Continue requesting a username until login succeeds.
                while True:

                    username = input("Enter username: ").strip()

                    # Reject empty usernames or usernames with spaces.
                    if not username or len(username.split()) != 1:
                        print("Enter a valid username.")
                        continue

                    # Encode and send the login request to the server.
                    connection.sendall(
                        f"LOGIN {username}\n".encode()
                    )

                    # Wait for the server's response.
                    response = reader.readline()

                    # An empty response indicates the connection closed.
                    if not response:
                        print("Server disconnected.")
                        return

                    print(response.strip())

                    # Exit the login loop after successful login.
                    if response.startswith("OK "):
                        break

                # ---------------- MAIN MENU ----------------

                # Continue displaying the menu until disconnection.
                while True:

                    show_menu()

                    # Read the user's selected operation.
                    choice = input("Select an option: ").strip()

                    # Allow custom commands for testing error handling.
                    if choice == "10":

                        command = input("Enter command: ").strip()

                        if not command:
                            print("Command cannot be empty.")
                            continue

                    # Retrieve the corresponding server command.
                    elif choice in commands:
                        command = commands[choice]

                    # Reject invalid menu options.
                    else:
                        print("Invalid menu option.")
                        continue

                    # Send the selected command through the TCP socket.
                    # The newline marks the end of the message.
                    connection.sendall(
                        (command + "\n").encode()
                    )

                    # Wait for confirmation or an error from the server.
                    response = reader.readline()

                    # Detect an unexpected server disconnection.
                    if not response:
                        print("Server disconnected.")
                        break

                    # Display the server's response.
                    print("\nServer:", response.strip())

                    # Exit the loop after requesting disconnection.
                    if command.upper() == "QUIT":
                        break

    # Handle connection failures and network errors.
    except OSError as error:
        print(f"Connection error: {error}")

    # Handle Ctrl+C or end-of-input gracefully.
    except (KeyboardInterrupt, EOFError):
        print("\nClient disconnected.")


# Execute main() when this file is run directly.
if __name__ == "__main__":
    main()
