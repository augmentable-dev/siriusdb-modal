import modal

image = modal.Image.from_registry(
    "siriusdb/sirius_dependencies_x86_64:stable"
).entrypoint(["/bin/bash"])

app = modal.App("siriusdb-modal", image=image)


@app.function(image=image, timeout=600, gpu="any")
def test():
    import subprocess

    output = subprocess.check_output(["nvidia-smi"], text=True)
    assert "Driver Version:" in output
    assert "CUDA Version:" in output
    print(output)
    print("Hello, world!")


@app.local_entrypoint()
def main():
    test.remote()
