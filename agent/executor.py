import subprocess

def execute_command(cmd):
    confirmation = input(f"Execute '{cmd}'? (y/n): ")
    if confirmation.lower() == "y":
        subprocess.run(cmd, shell=True)
    else:
        print("Command cancelled.")
