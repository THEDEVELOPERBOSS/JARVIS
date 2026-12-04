import subprocess

result = subprocess.run(
    ["grim", "-o", selected_monitor["output"], "-"],
    capture_output=True,
    check=True
)