#!/usr/bin/env bash
# 采集设备、运行内核模块、安装来源和本机 APT 模拟结果。
set -u
uname -r
lspci -nnk -d 10de:
nvidia-smi
printf 'nvidia_smi_status=%s\n' "$?"
modinfo nvidia
printf 'modinfo_status=%s\n' "$?"
dkms status
mokutil --sb-state
dpkg -S /usr/bin/nvidia-smi /usr/src/nvidia-580.119.02/dkms.conf
rg -n "Installation of the NVIDIA Accelerated Graphics Driver.*complete|Registering the kernel modules with DKMS" /var/log/nvidia-installer.log
rg 'NoNewPrivs|CapEff' /proc/self/status
sudo -n -l
ubuntu-drivers devices
apt-cache policy nvidia-driver-620-open linux-modules-nvidia-620-open-"$(uname -r)"
apt-get -s install nvidia-driver-620-open linux-modules-nvidia-620-open-"$(uname -r)"
