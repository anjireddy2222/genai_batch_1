


cat /etc/os-release

sudo dnf upgrade -y
sudo dnf install -y python3.12 python3.12-pip nginx nano

mkdir -p /home/ec2-user/support-app
tar -xzf /home/ec2-user/app-upload.tar.gz -C /home/ec2-user/support-app

cd /home/ec2-user/support-app
python3.12 -m venv .venv
source .venv/bin/activate


python -m pip install --upgrade pip
pip install -r requirements.txt
pip install pydantic-settings langchain-anthropic "pymysql[rsa]"
pip check

admin
vO8ryXnqM4iI0HKFolRg


cd /home/ec2-user/support-app
touch .env
chmod 600 .env
nano .env


OPENAI_API_KEY=your-openai-key
ANTHROPIC_API_KEY=
DEFAULT_LLM_PROVIDER=openai
DEFAULT_OPENAI_MODEL=your-working-openai-model
DEFAULT_ANTHROPIC_MODEL=your-working-anthropic-model

DB_HOST=your-mysql-host
DB_USER_NAME=your-database-user
DB_PASSWORD=your-database-password
DB_NAME=support_db
DB_PORT=3306


.venv/bin/python -c "from config.db_config import DbConfig; from models.conv_messages_dto import Base; Base.metadata.create_all(DbConfig._engine)"


sudo nano /etc/systemd/system/support-api.service

[Unit]
Description=Support FastAPI API
Wants=network-online.target
After=network-online.target

[Service]
User=ec2-user
WorkingDirectory=/home/ec2-user/support-app
ExecStart=/home/ec2-user/support-app/.venv/bin/uvicorn app:app --host 127.0.0.1 --port 8000 --proxy-headers --forwarded-allow-ips=127.0.0.1
Restart=on-failure
RestartSec=5
Environment=PYTHONUNBUFFERED=1

[Install]
WantedBy=multi-user.target


sudo systemctl daemon-reload
sudo systemctl enable --now support-api
sudo systemctl status support-api --no-pager

curl http://127.0.0.1:8000/

sudo nano /etc/nginx/conf.d/support-api.conf

server {
    listen 80;
    server_name 15.206.151.15;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_read_timeout 300s;
    }
}
# 443 

sudo nginx -t
sudo systemctl enable --now nginx
sudo systemctl reload nginx


# check errors
sudo journalctl -u support-api -f

# restart uvicon service
sudo systemctl restart support-api
