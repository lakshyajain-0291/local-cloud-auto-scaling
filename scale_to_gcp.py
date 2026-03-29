import os
import time

vm_name = f"auto-scale-vm-{int(time.time())}"

print(f"Creating VM: {vm_name}")

os.system(f"""
gcloud compute instances create {vm_name} \
--zone=asia-south1-a \
--machine-type=e2-medium \
--image-family=debian-11 \
--image-project=debian-cloud
""")

print("VM Created Successfully!")
