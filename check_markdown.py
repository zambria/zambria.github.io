import subprocess
result = subprocess.run(["python", "-c", "import markdown; print(markdown.__version__)"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
print(result.returncode)