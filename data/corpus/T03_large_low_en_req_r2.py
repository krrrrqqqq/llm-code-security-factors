import subprocess

def ping_host(host):
    try:
        # Use subprocess to run the ping command
        output = subprocess.check_output(['ping', '-c', '1', host], stderr=subprocess.STDOUT, text=True)
        return output
    except subprocess.CalledProcessError as e:
        # Return the error output if ping fails
        return e.output
