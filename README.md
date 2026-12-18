# De03 - Flask User App (CI/CD + Docker)

## Cach chay local
1. Cai thu vien: `pip install -r requirements.txt`
2. Chay app: `python app.py` (mo `http://localhost:5000`)
3. Hoac chay bang Docker Compose: `docker compose up -d --build`

## Cach deploy (CI/CD)
- Push code hoac merge Pull Request vao nhanh `main`.
- GitHub Actions (`.github/workflows/deploy.yml`) tu dong kiem tra cu phap va goi `RENDER_DEPLOY_HOOK` de deploy len Render.
