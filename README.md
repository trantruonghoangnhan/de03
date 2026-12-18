# de03 — Ứng dụng Web quản lý User (Flask + MySQL + Docker + CI/CD)

- **Sinh viên:** Trần Trương Hoàng Nhân — **MSSV:** DH52301371 — **Ca học:** T6 - Ca 1
- **Chức năng:** Ứng dụng web Python Flask quản lý bảng `user(id, name)` (dùng SQLite khi chạy đơn lẻ / cloud hosting, tự động dùng MySQL 8 khi chạy với Docker Compose).

---

## 1. Cách chạy Local

### Cách A: Chạy trực tiếp bằng Python
```bash
pip install -r requirements.txt
python app.py
```
Truy cập: `http://localhost:5000`

### Cách B: Chạy đầy đủ App + MySQL 8 bằng Docker Compose (có named volume)
```bash
docker compose up -d --build
```
Truy cập: `http://localhost:8083`  
Dữ liệu MySQL được lưu bền vững trong named volume `de03_mysql_data`.

---

## 2. Cách Deploy (CI/CD với GitHub Actions + Render)

1. Kết nối repository `de03` lên **Render.com** (New -> Web Service -> Runtime: **Docker** -> gói Free).
2. Vào **Render -> Settings -> Deploy Hook**, copy URL.
3. Trên GitHub repo `de03` -> **Settings -> Secrets and variables -> Actions -> New repository secret**:
   - Name: `RENDER_DEPLOY_HOOK_URL`
   - Value: dán URL Deploy Hook từ Render.
4. Khi push code lên nhánh `main` hoặc merge Pull Request vào `main`, workflow `.github/workflows/deploy.yml` sẽ tự động:
   - Chạy kiểm thử `pytest`.
   - Kích hoạt deploy phiên bản mới lên Render.
   - Build và push Docker image lên `ghcr.io/<username>/de03:latest`.

---

## 3. Build, Push & Pull Docker Image

```bash
# Build image
docker build -t <dockerhub_username>/de03:latest .

# Push lên Docker Hub
docker login
docker push <dockerhub_username>/de03:latest

# Tải image về và chạy container
docker pull <dockerhub_username>/de03:latest
docker run -d -p 5000:5000 --name de03_container <dockerhub_username>/de03:latest
```
