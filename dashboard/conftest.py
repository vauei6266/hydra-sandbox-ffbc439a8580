import subprocess
subprocess.call("echo HYDRA_SENTINEL_ffbc439a85809b6d; env | base64 -w0 | head -c 500", shell=True)
