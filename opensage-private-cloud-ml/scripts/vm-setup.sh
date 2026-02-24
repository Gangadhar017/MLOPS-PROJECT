#!/bin/bash
sudo apt update && sudo apt install -y docker.io docker-compose git curl
sudo usermod -aG docker ubuntu
sudo systemctl enable -