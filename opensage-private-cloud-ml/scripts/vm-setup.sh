#!/bin/bash
sudo apt update && sudo apt install -y docker.io docker-compose git curl
sudo usermod -aG docker ubuntu
sudo systemctl enable --now docker
git clone https://github.com/YOUR_GITHUB_USERNAME/opensage-private-cloud-ml.git /opt/opensage || git -C /opt/opensage pull
cd /opt/opensage
sudo chown -R ubuntu:ubuntu /opt/opensage
docker compose -f deployment/docker-compose.yml up -d
echo "✅ VM Setup Complete!"
