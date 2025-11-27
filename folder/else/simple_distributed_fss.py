import os
import random

# Simulate 3 DataNodes
data_nodes = {
    "Node1": {},
    "Node2": {},
    "Node3": {}
}

replication_factor = 2

def write_file(filename, content):
    chunk_size = 5
    chunks = [content[i:i+chunk_size] for i in range(0, len(content), chunk_size)]
    for idx, chunk in enumerate(chunks):
        nodes = random.sample(list(data_nodes.keys()), replication_factor)
        for node in nodes:
            data_nodes[node][f"{filename}_chunk{idx}"] = chunk
    print(f"File '{filename}' written in chunks with replication.")

def read_file(filename, num_chunks):
    file_content = ""
    for idx in range(num_chunks):
        for node in data_nodes:
            chunk_name = f"{filename}_chunk{idx}"
            if chunk_name in data_nodes[node]:
                file_content += data_nodes[node][chunk_name]
                break
    print(f"Read '{filename}': {file_content}")

def show_data_nodes():
    for node, files in data_nodes.items():
        print(f"{node} stores: {list(files.keys())}")

# --- Simulation ---
write_file("file1.txt", "HelloDistributedFS")
write_file("file2.txt", "PythonHDFSExample")
show_data_nodes()
read_file("file1.txt", 4)
read_file("file2.txt", 4)
