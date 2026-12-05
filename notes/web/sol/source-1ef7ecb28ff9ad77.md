---
type: document
title: "Installing the NVIDIA Container Toolkit — NVIDIA Container Toolkit"
resource: https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/install-guide.html
description: Findings from the retrieved public document.
source_sha256: 458967b5e8038765477816135b8b1607dd1ede2591103aacde64ba4c76840bba
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- NVIDIA documents a known issue in which reloading the systemd daemon can cause containers to lose access to requested GPUs on systems using systemd cgroup drivers. [Primary source](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/install-guide.html)
- For containerd, nvidia-ctk creates an NVIDIA drop-in by default and updates the main configuration so that containerd imports it. [Primary source](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/install-guide.html)
