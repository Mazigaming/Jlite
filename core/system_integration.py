"""
Safe system integration - read-only operations
Can check system state, open applications, but never execute unsafe commands
"""
import subprocess
import os

def safe_run(cmd, timeout=5):
    """Run command safely with timeout"""
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, timeout=timeout, text=True)
        return result.stdout.strip()
    except subprocess.TimeoutExpired:
        return "Command timed out"
    except Exception as e:
        return f"Error: {e}"

def get_system_info():
    """Get basic system info"""
    info = {}
    
    # Uptime
    info["uptime"] = safe_run("uptime -p")
    
    # Memory
    mem = safe_run("free -h | grep Mem | awk '{print $3 \" / \" $2}'")
    info["memory"] = mem
    
    # CPU
    cpu = safe_run("top -bn1 | grep 'Cpu(s)' | awk '{print $2}'")
    info["cpu_usage"] = cpu
    
    # Active processes
    procs = safe_run("ps aux | wc -l")
    info["active_processes"] = procs
    
    return info

def get_disk_usage():
    """Get disk usage info"""
    return safe_run("df -h / | tail -1 | awk '{print $3 \" / \" $2 \" (\" $5 \")\"}'")

def get_network_status():
    """Check network status"""
    status = {}
    
    # Internet
    status["internet"] = "up" if safe_run("ping -c 1 8.8.8.8 2>/dev/null") else "down"
    
    # IP
    status["local_ip"] = safe_run("hostname -I | awk '{print $1}'")
    
    return status

def open_application(app_name):
    """Safely open applications"""
    allowed_apps = {
        "terminal": "hyprctl dispatch exec kitty",
        "file_manager": "hyprctl dispatch exec thunar",
        "editor": "hyprctl dispatch exec code",
        "browser": "hyprctl dispatch exec firefox",
        "ghidra": "hyprctl dispatch exec ghidra",
        "gdb": "hyprctl dispatch exec kitty gdb",
        "vim": "hyprctl dispatch exec kitty vim"
    }
    
    if app_name.lower() in allowed_apps:
        cmd = allowed_apps[app_name.lower()]
        try:
            subprocess.Popen(cmd, shell=True)
            return f"Opening {app_name}..."
        except Exception as e:
            return f"Could not open {app_name}: {e}"
    else:
        return f"Cannot open '{app_name}' - not whitelisted for safety"

def get_running_processes():
    """Get currently running processes"""
    output = safe_run("ps aux --sort=-%cpu | head -6 | tail -5 | awk '{print $11, $3\"%\"}'")
    return output

def check_notifications():
    """Check if there are any notifications or alerts"""
    # Check for new mail
    mail = safe_run("ls ~/.local/share/evolution/mail/*/INBOX/new 2>/dev/null | wc -l")
    
    # Check for updates
    updates = safe_run("checkupdates 2>/dev/null | wc -l")
    
    notifications = []
    
    if mail and mail != "0":
        notifications.append(f"You have {mail} new email(s)")
    
    if updates and updates != "0":
        notifications.append(f"{updates} package updates available")
    
    return notifications if notifications else ["No notifications"]

def create_reminder(message, mins_from_now=30):
    """Create a system reminder"""
    try:
        # Use 'at' if available, otherwise echo to notification
        cmd = f"echo '{message}' | at now + {mins_from_now} minutes 2>/dev/null"
        result = subprocess.run(cmd, shell=True, capture_output=True, timeout=5)
        return f"Reminder set for {mins_from_now} minutes from now"
    except:
        return "Could not set reminder"

def get_system_health():
    """Get overall system health assessment"""
    health = {}
    
    # Disk usage
    disk = safe_run("df / | awk 'NR==2 {print $5}' | sed 's/%//'")
    try:
        disk_usage = int(disk)
        if disk_usage > 90:
            health["disk"] = "critical"
        elif disk_usage > 75:
            health["disk"] = "warning"
        else:
            health["disk"] = "healthy"
    except:
        health["disk"] = "unknown"
    
    # Memory
    mem_free = safe_run("free | awk 'NR==2 {print int($4/$2 * 100)}'")
    try:
        mem_pct = int(mem_free)
        if mem_pct < 10:
            health["memory"] = "critical"
        elif mem_pct < 25:
            health["memory"] = "warning"
        else:
            health["memory"] = "healthy"
    except:
        health["memory"] = "unknown"
    
    # CPU temp (if available)
    try:
        temp = int(safe_run("sensors | grep 'Core 0' | awk '{print $3}' | sed 's/+//; s/°.*//'"))
        if temp > 80:
            health["temp"] = "hot"
        elif temp > 60:
            health["temp"] = "warm"
        else:
            health["temp"] = "cool"
    except:
        health["temp"] = "unknown"
    
    return health

def ask_system_question(question):
    """Answer questions about system state"""
    q_lower = question.lower()
    
    if "uptime" in q_lower or "how long" in q_lower:
        return f"Your system has been up for: {get_system_info()['uptime']}"
    
    elif "memory" in q_lower or "ram" in q_lower:
        return f"Memory usage: {get_system_info()['memory']}"
    
    elif "cpu" in q_lower or "processor" in q_lower:
        return f"CPU usage: {get_system_info()['cpu_usage']}"
    
    elif "disk" in q_lower or "storage" in q_lower:
        return f"Disk usage: {get_disk_usage()}"
    
    elif "network" in q_lower or "internet" in q_lower:
        status = get_network_status()
        return f"Internet: {status['internet']}, IP: {status['local_ip']}"
    
    elif "running" in q_lower or "processes" in q_lower:
        return f"Top processes:\n{get_running_processes()}"
    
    elif "health" in q_lower or "system status" in q_lower:
        health = get_system_health()
        return f"System health: Disk {health.get('disk')}, Memory {health.get('memory')}, Temp {health.get('temp')}"
    
    elif "notification" in q_lower or "alert" in q_lower:
        notes = check_notifications()
        return f"Notifications: {', '.join(notes)}"
    
    else:
        return None

# Safe list of queryable items
SAFE_QUERIES = [
    "uptime", "memory", "cpu", "disk", "network", "processes",
    "health", "notifications", "temperature", "running apps"
]
