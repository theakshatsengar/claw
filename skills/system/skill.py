"""System information and operations skill"""

import platform
import os
import subprocess


def get_system_info():
    """Get system information without psutil"""
    info = {
        "os": platform.system(),
        "os_version": platform.version(),
        "architecture": platform.machine(),
        "processor": platform.processor(),
    }
    
    # Try to get memory info from /proc/meminfo
    try:
        with open('/proc/meminfo', 'r') as f:
            for line in f:
                if 'MemTotal' in line:
                    info['memory_total_kb'] = line.split()[1]
                elif 'MemAvailable' in line:
                    info['memory_available_kb'] = line.split()[1]
    except:
        pass
    
    return info


def get_processes():
    """List running processes using ps"""
    try:
        result = subprocess.run(
            ['ps', 'aux', '--sort=-cpu'],
            capture_output=True,
            text=True
        )
        lines = result.stdout.split('\n')[:11]  # Header + top 10
        return '\n'.join(lines)
    except:
        return "Process listing not available"


def register(registry):
    """Register system tools"""
    registry.register(
        name="system_info",
        description="Get system information (OS, CPU, memory, disk)",
        execute=get_system_info
    )
    
    registry.register(
        name="list_processes",
        description="List running processes",
        execute=get_processes
    )
