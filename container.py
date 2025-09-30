import docker

# Initialize Docker client
client = docker.from_env()

# Simple container run
result = client.containers.run("alpine", "echo hello world", remove=True)
print(result.decode())

# Container with more control
container = client.containers.create(
    "alpine",
    command="sh",
    tty=True,
    stdin_open=True,
    detach=True
)

container.start()
print(f"Container {container.name} started")

# Check container status
container.reload()
print(f"Status: {container.status}")

# Execute command inside running container
exec_result = container.exec_run("ls -la")
print(exec_result.output.decode())

container.stop()
container.remove()
print("Container cleaned up")