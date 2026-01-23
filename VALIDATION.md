# Validation Report

**Date:** 2026-01-22

## 1. Visual Verification

### Google Drive
Below is a screenshot of the Google Drive to confirm the file has been uploaded successfully.
**1. Folder Structure Created:**
![Screenshot of Google Drive 1](docs/headless_proof1.JPG)
**2. File Uploaded Successfully:**
![Screenshot of Google Drive 2](docs/headless_proof2.JPG)

## 2. Environment Setup Log (Vagrant)
The following log demonstrates the successful provisioning and SSH connection to the pristine Ubuntu VM.

```powershell
(base) PS C:\Users\hwong\OneDrive\Desktop\python_gdrive_cli> vagrant up
Bringing machine 'default' up with 'virtualbox' provider...
==> default: Checking if box 'ubuntu/jammy64' version '20241002.0.0' is up to date...
==> default: Clearing any previously set forwarded ports...
==> default: Preparing network interfaces based on configuration...
    default: Adapter 1: nat
==> default: Forwarding ports...
    default: 22 (guest) => 2222 (host) (adapter 1)
==> default: Running 'pre-boot' VM customizations...
==> default: Booting VM...
==> default: Waiting for machine to boot. This may take a few minutes...
    default: SSH address: 127.0.0.1:2222
    default: SSH username: vagrant
    default: SSH auth method: private key
==> default: Machine booted and ready!
==> default: Checking for guest additions in VM...
    default: The guest additions on this VM do not match the installed version of
    default: VirtualBox! In most cases this is fine, but in rare cases it can
    default: prevent things such as shared folders from working properly. If you see
    default: shared folder errors, please make sure the guest additions within the
    default: virtual machine match the version of VirtualBox you have installed on
    default: your host and reload your VM.
    default:
    default: Guest Additions Version: 6.0.0 r127566
    default: VirtualBox Version: 7.2
==> default: Mounting shared folders...
    default: C:/Users/hwong/OneDrive/Desktop/python_gdrive_cli => /vagrant
==> default: Machine already provisioned. Run `vagrant provision` or use the `--provision`
==> default: flag to force provisioning. Provisioners marked to run always will still run.

(base) PS C:\Users\hwong\OneDrive\Desktop\python_gdrive_cli> vagrant ssh
Welcome to Ubuntu 22.04.5 LTS (GNU/Linux 5.15.0-164-generic x86_64)

 * Documentation:  https://help.ubuntu.com
 * Management:     https://landscape.canonical.com
 * Support:        https://ubuntu.com/pro

 System information as of Fri Jan 23 20:59:08 UTC 2026

  System load:             0.05
  Usage of /:              5.6% of 38.70GB
  Memory usage:            20%
  Swap usage:              0%
  Processes:               94
  Users logged in:         0
  IPv4 address for enp0s3: 10.0.2.15
  IPv6 address for enp0s3: fd17:625c:f037:2:28:41ff:fee4:55a4

Last login: Thu Jan 22 20:45:46 2026 from 10.0.2.2
vagrant@ubuntu-jammy:~$ cd /vagrant
vagrant@ubuntu-jammy:/vagrant$ 
```

## 3. Python Script Execution Log
The following log captures the execution of the Python script within the headless environment. It shows the OOB (Out-of-Band) authentication flow followed by the path resolution and upload process.

```bash
vagrant@ubuntu-jammy:/vagrant$ python3 google_drive_upload.py --source-file test.txt --destination-path "Headless/Test"

/usr/local/lib/python3.10/dist-packages/google/api_core/_python_version_support.py:275: FutureWarning: You are using a Python version (3.10.12) which Google will stop supporting...
  warnings.warn(message, FutureWarning)
Authentication required. Using console-based flow for headless environments.

================================================================================
1. Visit this URL in your browser to authorize the application:

https://accounts.google.com/o/oauth2/auth?XXXXXXXXXXX

2. After authorizing, copy the verification code provided by Google.
3. Paste the code below.
================================================================================

Enter the authorization code: XXXXXXXXXXXXXX

Resolving remote path: 'Headless/Test'...
Created folder: Headless (ID: 1JuYh2xaRkfXmrth2T2jIuVMSPNM8y2S9)
Created folder: Test (ID: 1LijX4aXupnpg6kUCIgFThUzBahbpQxno)
Uploading 'test.txt' to folder ID '1LijX4aXupnpg6kUCIgFThUzBahbpQxno'...
Success! File ID: 1UOzL98l-3P9ZM8zsmiWt3XhtykxuZwXR

vagrant@ubuntu-jammy:/vagrant$ 
```
 