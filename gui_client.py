
import socket
import threading
import tkinter as tk
from tkinter import messagebox

# Server configuration
HOST = "127.0.0.1"
PORT = 5091


class SmartHomeGUI:

    def __init__(self, root):

        self.root = root
        self.root.title("Smart Home Control")
        self.root.geometry("620x650")
        self.root.configure(bg="#F5F1EB")

        # Socket and connection information
        self.connection = None
        self.reader = None
        self.connected = False
        self.busy = False

        # Handle window closure
        self.root.protocol("WM_DELETE_WINDOW", self.close_window)

        self.show_login()

    # ---------------- LOGIN INTERFACE ----------------

    def show_login(self):

        self.clear_window()

        tk.Label(
            self.root,
            text="SMART HOME",
            font=("Arial", 30, "bold"),
            bg="#F5F1EB",
            fg="#253D38"
        ).pack(pady=(100, 10))

        tk.Label(
            self.root,
            text="Connect to your smart-home server",
            font=("Arial", 14),
            bg="#F5F1EB"
        ).pack(pady=10)

        tk.Label(
            self.root,
            text="Username",
            font=("Arial", 12),
            bg="#F5F1EB"
        ).pack(pady=(25, 5))

        self.username_entry = tk.Entry(
            self.root,
            font=("Arial", 16),
            justify="center",
            width=22
        )
        self.username_entry.pack(pady=10)

        self.login_button = tk.Button(
            self.root,
            text="Connect",
            font=("Arial", 14, "bold"),
            width=18,
            command=self.login
        )
        self.login_button.pack(pady=20)

        self.username_entry.bind(
            "<Return>", lambda event: self.login()
        )

        self.username_entry.focus_set()

    # ---------------- TCP LOGIN ----------------

    def login(self):

        if self.busy:
            return

        username = self.username_entry.get().strip()

        # Validate username before sending it to the server
        if not username or len(username.split()) != 1:
            messagebox.showerror(
                "Login Error",
                "Enter a username without spaces."
            )
            return

        self.busy = True
        self.login_button.config(state="disabled")

        # Perform network operations in a background thread
        # so the GUI remains responsive.
        threading.Thread(
            target=self.connect_to_server,
            args=(username,),
            daemon=True
        ).start()

    def connect_to_server(self, username):

        connection = None
        reader = None

        try:

            # Establish TCP connection
            connection = socket.create_connection(
                (HOST, PORT), timeout=5
            )

            # Read newline-terminated server messages
            reader = connection.makefile(
                "r", encoding="utf-8"
            )

            # Receive welcome message
            welcome = reader.readline()

            if not welcome:
                raise ConnectionError("Server disconnected.")

            # Send username to the server
            connection.sendall(
                f"LOGIN {username}\n".encode("utf-8")
            )

            response = reader.readline().strip()

            if not response.startswith("OK "):
                raise ConnectionError(
                    response or "Login failed."
                )

            self.connection = connection
            self.reader = reader
            self.connected = True
            self.username = username

            # Tkinter widgets must be updated on the main thread.
            self.root.after(0, self.login_success)

        except (OSError, UnicodeError) as error:

            if reader:
                reader.close()

            if connection:
                connection.close()

            self.root.after(
                0, self.login_failed, str(error)
            )

    def login_success(self):

        self.busy = False
        self.show_dashboard()

        # Request the current shared device states.
        self.send_command("STATUS")

    def login_failed(self, error):

        self.busy = False
        self.login_button.config(state="normal")

        messagebox.showerror("Connection Error", error)

    # ---------------- MAIN DASHBOARD ----------------

    def show_dashboard(self):

        self.clear_window()

        tk.Label(
            self.root,
            text="Smart Home Dashboard",
            font=("Arial", 23, "bold"),
            bg="#F5F1EB",
            fg="#253D38"
        ).pack(pady=(20, 5))

        tk.Label(
            self.root,
            text=f"Connected as: {self.username}",
            font=("Arial", 13),
            bg="#F5F1EB",
            fg="#46805D"
        ).pack(pady=(0, 15))

        # Store the status of each device for display.
        self.states = {
            "LIGHT": tk.StringVar(value="Unknown"),
            "FAN": tk.StringVar(value="Unknown"),
            "DOOR": tk.StringVar(value="Unknown")
        }

        self.action_buttons = []

        # Create one control section for each device.
        self.create_device(
            "Light", "LIGHT",
            "ON", "OFF"
        )

        self.create_device(
            "Fan", "FAN",
            "ON", "OFF"
        )

        self.create_device(
            "Door Lock", "DOOR",
            "LOCK", "UNLOCK"
        )

        # Additional server commands
        controls = tk.Frame(
            self.root, bg="#F5F1EB"
        )
        controls.pack(pady=15)

        self.add_button(
            controls, "Refresh Status",
            lambda: self.send_command("STATUS")
        )

        self.add_button(
            controls, "Online Users",
            lambda: self.send_command("LIST")
        )

        self.add_button(
            controls, "Ping Server",
            lambda: self.send_command("PING")
        )

        # Custom command field for testing invalid input.
        custom_frame = tk.Frame(
            self.root, bg="#F5F1EB"
        )
        custom_frame.pack(pady=5)

        self.custom_entry = tk.Entry(
            custom_frame,
            font=("Arial", 12),
            width=27
        )
        self.custom_entry.pack(
            side="left", padx=5
        )

        self.add_button(
            custom_frame, "Send Command",
            self.send_custom_command
        )

        # Display confirmation and error messages.
        self.response = tk.StringVar(
            value="Connected successfully"
        )

        tk.Label(
            self.root,
            textvariable=self.response,
            font=("Arial", 12),
            bg="#E3EAE5",
            fg="#253D38",
            wraplength=540,
            padx=15,
            pady=15
        ).pack(fill="x", padx=30, pady=10)

        self.add_button(
            self.root, "Disconnect",
            lambda: self.send_command("QUIT")
        )

    # ---------------- DEVICE CONTROLS ----------------

    def create_device(self, title, device, action1, action2):

        frame = tk.Frame(
            self.root,
            bg="white",
            padx=15,
            pady=10
        )
        frame.pack(
            fill="x", padx=30, pady=5
        )

        tk.Label(
            frame,
            text=title,
            font=("Arial", 16, "bold"),
            bg="white",
            fg="#253D38"
        ).pack(side="left")

        # Device status is obtained from the server.
        tk.Label(
            frame,
            textvariable=self.states[device],
            font=("Arial", 12, "bold"),
            bg="white",
            fg="#46805D"
        ).pack(side="left", padx=15)

        button_frame = tk.Frame(
            frame, bg="white"
        )
        button_frame.pack(side="right")

        self.add_button(
            button_frame,
            action1,
            lambda: self.send_command(
                f"SET {device} {action1}"
            )
        )

        self.add_button(
            button_frame,
            action2,
            lambda: self.send_command(
                f"SET {device} {action2}"
            )
        )

    def add_button(self, parent, text, command):

        button = tk.Button(
            parent,
            text=text,
            font=("Arial", 11, "bold"),
            command=command,
            padx=7,
            pady=5
        )

        button.pack(side="left", padx=4)
        self.action_buttons.append(button)

    # ---------------- COMMAND COMMUNICATION ----------------

    def send_custom_command(self):

        command = self.custom_entry.get().strip()

        if not command:
            messagebox.showwarning(
                "Input Error", "Enter a command."
            )
            return

        self.send_command(command)

    def send_command(self, command):

        # Allow only one request at a time per client.
        if not self.connected or self.busy:
            return

        self.busy = True

        for button in self.action_buttons:
            button.config(state="disabled")

        # Background thread prevents network waiting
        # from freezing the graphical interface.
        threading.Thread(
            target=self.exchange_message,
            args=(command,),
            daemon=True
        ).start()

    def exchange_message(self, command):

        try:

            # Send a UTF-8, newline-terminated message.
            self.connection.sendall(
                (command + "\n").encode("utf-8")
            )

            response = self.reader.readline().strip()

            if not response:
                raise ConnectionError(
                    "Server disconnected."
                )

            # After successful device control,
            # retrieve the latest shared device states.
            status = None

            if command.upper().startswith("SET ") \
                    and response.startswith("OK "):

                self.connection.sendall(b"STATUS\n")
                status = self.reader.readline().strip()

                if not status:
                    raise ConnectionError(
                        "Server disconnected."
                    )

            self.root.after(
                0,
                self.handle_response,
                command,
                response,
                status
            )

        except (OSError, UnicodeError) as error:

            self.root.after(
                0, self.handle_connection_error, str(error)
            )

    # ---------------- RESPONSE HANDLING ----------------

    def handle_response(self, command, response, status):

        self.busy = False

        if response == "BYE":

            self.close_connection()

            # Return to the login screen.
            self.show_login()
            return

        self.response.set(response)

        if command.upper() == "STATUS":
            self.update_device_status(response)

        if status:
            self.update_device_status(status)

        for button in self.action_buttons:
            button.config(state="normal")

    def update_device_status(self, response):

        # Example:
        # LIGHT: ON | FAN: OFF | DOOR: LOCKED

        for item in response.split("|"):

            if ":" in item:

                device, state = item.split(":", 1)

                device = device.strip().upper()
                state = state.strip()

                if device in self.states:
                    self.states[device].set(state)

    def handle_connection_error(self, error):

        self.busy = False
        self.close_connection()

        messagebox.showerror(
            "Connection Error", error
        )

        self.show_login()

    # ---------------- RESOURCE CLEANUP ----------------

    def close_connection(self):

        self.connected = False

        if self.connection:

            try:
                self.connection.shutdown(socket.SHUT_RDWR)
            except OSError:
                pass

        if self.reader:
            self.reader.close()
            self.reader = None

        if self.connection:
            self.connection.close()
            self.connection = None

    def clear_window(self):

        for widget in self.root.winfo_children():
            widget.destroy()

    def close_window(self):

        if self.busy:
            messagebox.showinfo(
                "Please Wait",
                "Wait for the current request to finish."
            )
            return

        self.close_connection()
        self.root.destroy()


# Start the graphical client application.
if __name__ == "__main__":

    root = tk.Tk()
    app = SmartHomeGUI(root)
    root.mainloop()
