"""Terminal/command execution skill"""

import subprocess


def run_command(command: str, shell: bool = True):
    """Execute terminal command"""
    try:
        result = subprocess.run(
            command,
            shell=shell,
            capture_output=True,
            text=True,
            timeout=30
        )
        return {
            "stdout": result.stdout,
            "stderr": result.stderr,
            "returncode": result.returncode,
            "success": result.returncode == 0
        }
    except subprocess.TimeoutExpired:
        return {"error": "Command timed out"}
    except Exception as e:
        return {"error": str(e)}


def register(registry):
    """Register terminal tools"""
    registry.register(
        name="terminal",
        description="Execute terminal commands",
        execute=run_command,
        parameters={"command": "str"}
    )
