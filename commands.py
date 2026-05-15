import platform
import subprocess

class CommandRunner:

    @staticmethod
    def run_linux(command, sudo_password=None):

        is_sudo = command[0] == "sudo"

        kwargs = {
            "check": True,
            "text": True,
            "capture_output": True
        }

        # If sudo password provided
        if is_sudo and sudo_password:
            kwargs["input"] = sudo_password + "\n"

            # Add -S if not already present
            if "-S" not in command:
                command.insert(1, "-S")

            # Hide sudo password prompt
            if "-p" not in command:
                command.insert(2, "-p")
                command.insert(3, "")

        return subprocess.run(command, **kwargs)

    @staticmethod
    def run_windows(command):

        return subprocess.run(
            ["cmd", "/c"] + command,
            check=True,
            text=True,
            capture_output=True
        )

    @classmethod
    def run(
        cls,
        linux_cmd,
        windows_cmd,
        sudo_password=None
    ):

        os_name = platform.system()

        if os_name == "Windows":
            return cls.run_windows(windows_cmd)

        return cls.run_linux(
            linux_cmd,
            sudo_password=sudo_password
        )