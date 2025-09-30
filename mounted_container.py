# mounted_container.py
import docker
import os

client = docker.from_env()

# Create host directory
host_dir = os.path.abspath("./shared_data")
os.makedirs(host_dir, exist_ok=True)

# Create container with mounted directory
container = client.containers.create(
    "alpine",
    command="sh",
    tty=True,
    stdin_open=True,
    mounts=[
        docker.types.Mount(
            target="/app",
            source=host_dir,
            type="bind"
        )
    ]
)

container.start()

# Create file inside container
container.exec_run("touch /app/container_created_file.txt")
container.exec_run("echo 'Hello from container' > /app/message.txt")

# List files from container perspective
result = container.exec_run("ls -la /app")
print("Files in container /app:")
print(result.output.decode())

container.stop()
container.remove()

# Verify files exist on host
print("\nFiles in host directory:")
for file in os.listdir(host_dir):
    print(file)