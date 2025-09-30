import docker
import os

def main():
    client = docker.from_env()
    
    # Setup
    host_dir = os.path.abspath("./workspace")
    os.makedirs(host_dir, exist_ok=True)
    
    # Create script file on host
    script_content = """#!/bin/bash
echo "Running initialization script..."
python3 --version
pip3 --version
echo "Setup complete"
"""
    
    with open(os.path.join(host_dir, "init.sh"), "w") as f:
        f.write(script_content)
    
    # Create container with mount
    container = client.containers.create(
        "ubuntu:20.04",
        command="bash",
        tty=True,
        stdin_open=True,
        mounts=[
            docker.types.Mount(
                target="/workspace",
                source=host_dir,
                type="bind"
            )
        ]
    )
    
    print(f"Created container: {container.name}")
    container.start()
    
    # Install dependencies
    container.exec_run("apt-get update")
    container.exec_run("apt-get install -y python3 python3-pip")
    
    # Make script executable and run it
    container.exec_run("chmod +x /workspace/init.sh")
    result = container.exec_run("/workspace/init.sh")
    print("Script output:")
    print(result.output.decode())
    
    # Cleanup
    container.stop()
    container.remove()
    print("Workflow complete")

if __name__ == "__main__":
    main()