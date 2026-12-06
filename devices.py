
import threading

# Dictionary storing the initial states of simulated devices.
# All connected clients share these device states.
devices = {
    "LIGHT": "OFF",
    "FAN": "OFF",
    "DOOR": "LOCKED"
}

# Prevents multiple threads from modifying device states
# at the same time, avoiding race conditions.
device_lock = threading.Lock()


# Returns the current status of all devices.
def get_status():
    # Acquire the lock before reading shared data.
    with device_lock:
        return " | ".join(
            f"{name}: {state}"
            for name, state in devices.items()
        )


# Changes the state of a requested device.
def control_device(device, action):

    # Convert input to uppercase for case-insensitive commands.
    device = device.upper()
    action = action.upper()

    # Protect shared device states during modification.
    with device_lock:

        # Check whether the requested device exists.
        if device not in devices:
            return "ERROR Device not found"

        # The door uses LOCK and UNLOCK commands.
        if device == "DOOR":
            if action == "LOCK":
                devices[device] = "LOCKED"
            elif action == "UNLOCK":
                devices[device] = "UNLOCKED"
            else:
                return "ERROR Door supports LOCK or UNLOCK"

        # The light and fan use ON and OFF commands.
        else:
            if action not in ("ON", "OFF"):
                return "ERROR Device supports ON or OFF"

            devices[device] = action

        # Return confirmation of the updated device state.
        return f"OK {device} is now {devices[device]}"
