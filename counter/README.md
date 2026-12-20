# 試算工具計數器

統計官網試算工具的使用次數與不重複人數，頁面不顯示數字。

## 運作方式
- 訪客第一次調整試算數量時，網頁 POST `/api/calc-use`，body 為 `{"vid": "隨機UUID"}`。
- vid 存在訪客瀏覽器 localStorage（key: `buylemon_calc_vid`），用來辨識不重複人數，不含個資。
- `counter.py` 在主機 127.0.0.1:8765 接收，每次寫一行 JSON 到 `~/calc-counter/uses.jsonl`。
- nginx 將 `/api/calc-use` proxy 到 127.0.0.1:8765。

## 安裝（Ubuntu 主機）
```bash
mkdir -p ~/calc-counter
cp counter/counter.py ~/calc-counter/
sudo cp counter/calc-counter.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable --now calc-counter
```
nginx server block 加入：
```nginx
location = /api/calc-use {
    proxy_pass http://127.0.0.1:8765;
    proxy_set_header Host $host;
}
```
然後 `sudo nginx -t && sudo systemctl reload nginx`。

## 查數字
```bash
wc -l ~/calc-counter/uses.jsonl        # 使用次數
python3 -c "import json;print(len({json.loads(l)['vid'] for l in open('/home/ubuntu/calc-counter/uses.jsonl')}))"  # 不重複人數
```
