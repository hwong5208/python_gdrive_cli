# -*- mode: ruby -*-
# vi: set ft=ruby :

Vagrant.configure("2") do |config|
  # Use Ubuntu Server 22.04 LTS (Jammy Jellyfish)
  config.vm.box = "ubuntu/jammy64"

  # Sync the current directory to /vagrant in the VM
  config.vm.synced_folder ".", "/vagrant"

  # Provider-specific configuration
  config.vm.provider "virtualbox" do |vb|
    vb.gui = false
    vb.memory = "1024"
    vb.cpus = 1
  end

  # Provisioning script
  config.vm.provision "shell", inline: <<-SHELL
    export DEBIAN_FRONTEND=noninteractive
    apt-get update
    
    # --- Requirement: Python Environment for Plug-and-Play Testing ---
    # Install pip and requirements so the script can be run immediately
    apt-get install -y python3-pip
    if [ -f /vagrant/requirements.txt ]; then
        echo "Installing requirements from /vagrant/requirements.txt..."
        pip3 install -r /vagrant/requirements.txt
    fi

    # --- Requirement: Ansible Provision User ---
    # Create the ansible_provision user with specified credentials
    if ! id "ansible_provision" &>/dev/null; then
        echo "Creating ansible_provision user..."
        useradd -m -s /bin/bash ansible_provision
        echo "ansible_provision:Granite1Pecan2Snore" | chpasswd
        usermod -aG sudo ansible_provision
        # Grant passwordless sudo for convenience in automation
        echo "ansible_provision ALL=(ALL) NOPASSWD:ALL" > /etc/sudoers.d/ansible_provision
    fi
  SHELL
end
