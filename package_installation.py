import docker

client = docker.from_env()

# Create Ubuntu container for package installation
container = client.containers.create(
    "ubuntu:20.04",
    command="bash",
    tty=True,
    stdin_open=True
)

container.start()

# Update package list
update_result = container.exec_run("apt-get update")
print("Package update:", update_result.exit_code)

# Install Python
install_result = container.exec_run("apt-get install -y python3 python3-pip")
print("Python installation:", install_result.exit_code)

# Verify installation
python_check = container.exec_run("python3 --version")
print("Python version:", python_check.output.decode().strip())

# Install pip package
pip_install = container.exec_run("pip3 install requests")
print("Pip install:", pip_install.exit_code)

# Test installed package
test_result = container.exec_run("python3 -c 'import requests; print(requests.__version__)'")
print("Requests version:", test_result.output.decode().strip())

container.stop()
container.remove()