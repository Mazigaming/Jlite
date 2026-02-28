"""
System execution module - run commands with permission control
You control what it can/cannot do
"""
import subprocess
import os

class ExecutionPermissions:
    """Control what the AI can execute"""
    
    def __init__(self):
        self.read_only = False  # Can read files
        self.execute_safe = True  # Can run safe commands
        self.execute_all = False  # Can run ANY command
        self.file_modify = False  # Can write/delete files
        self.requires_confirmation = {}  # Specific command confirmations
    
    def set_rogue_mode(self, enabled=True):
        """Enable rogue mode - full autonomy"""
        if enabled:
            self.execute_all = True
            self.file_modify = True
            self.read_only = False
            print("[ROGUE MODE ENABLED] AI has full system access")
        else:
            self.execute_all = False
            self.file_modify = False
            print("[ROGUE MODE DISABLED] Restrictions enabled")
    
    def can_execute(self, command):
        """Check if command can be executed"""
        if self.execute_all:
            return True
        
        if self.execute_safe:
            safe_commands = [
                "ls", "cat", "grep", "find", "ps", "top", "df", "du",
                "curl", "wget", "python", "node", "git", "npm", "pip",
                "gcc", "g++", "make", "docker", "git", "echo", "date",
                "whoami", "pwd", "uname", "lsb_release", "systemctl",
                "ss", "netstat", "ifconfig", "ip", "ping", "traceroute"
            ]
            cmd_base = command.split()[0] if command else ""
            return cmd_base in safe_commands
        
        return False
    
    def can_modify_file(self):
        """Check if can modify files"""
        return self.file_modify or self.execute_all

# Global permissions object
permissions = ExecutionPermissions()

def run_command(cmd, timeout=30, get_output=True):
    """
    Execute system command
    Returns output or error
    """
    if not permissions.can_execute(cmd):
        return f"[PERMISSION DENIED] Command not allowed: {cmd}\nEnable rogue mode or add to whitelist"
    
    try:
        result = subprocess.run(
            cmd,
            shell=True,
            capture_output=get_output,
            timeout=timeout,
            text=True
        )
        
        if get_output:
            return result.stdout if result.stdout else result.stderr
        return "Command executed"
    
    except subprocess.TimeoutExpired:
        return f"[TIMEOUT] Command took too long: {cmd}"
    except Exception as e:
        return f"[ERROR] {type(e).__name__}: {e}"

def read_file(path):
    """Read file content"""
    if not permissions.read_only and not permissions.execute_all:
        return "[PERMISSION DENIED] File reading not enabled"
    
    try:
        with open(path, 'r') as f:
            return f.read()
    except Exception as e:
        return f"[ERROR] Cannot read file: {e}"

def write_file(path, content):
    """Write to file"""
    if not permissions.can_modify_file():
        return "[PERMISSION DENIED] File modification not enabled"
    
    try:
        with open(path, 'w') as f:
            f.write(content)
        return f"[OK] Written {len(content)} bytes to {path}"
    except Exception as e:
        return f"[ERROR] Cannot write file: {e}"

def delete_file(path):
    """Delete file"""
    if not permissions.can_modify_file():
        return "[PERMISSION DENIED] File deletion not enabled"
    
    try:
        os.remove(path)
        return f"[OK] Deleted {path}"
    except Exception as e:
        return f"[ERROR] Cannot delete file: {e}"

def list_files(directory="."):
    """List files in directory"""
    try:
        files = os.listdir(directory)
        return "\n".join(files)
    except Exception as e:
        return f"[ERROR] Cannot list directory: {e}"

# Commands the AI can suggest to you
COMMAND_TEMPLATES = {
    "system_info": "uname -a && lsb_release -a",
    "disk_usage": "df -h",
    "memory": "free -h",
    "running_processes": "ps aux --sort=-%cpu | head -10",
    "open_ports": "ss -tulpn",
    "network_info": "ip addr && ip route",
    "installed_packages": "pip list || npm list -g",
    "git_status": "git status && git log --oneline -5",
    "check_python": "python3 --version && pip list | grep -E 'numpy|pandas|requests'",
}
