"""把 src/app.html 與函式庫、背景圖合併成單一檔案 index.html。
使用方式：npm install 之後執行 python3 build.py
"""
import base64, pathlib

root = pathlib.Path(__file__).parent
html = (root / "src/app.html").read_text(encoding="utf8")
xlsx = (root / "node_modules/xlsx/dist/xlsx.full.min.js").read_text(encoding="utf8").replace("</script", "<\\/script")
pptx = (root / "node_modules/pptxgenjs/dist/pptxgen.bundle.js").read_text(encoding="utf8").replace("</script", "<\\/script")
bg = base64.b64encode((root / "src/bg.jpg").read_bytes()).decode()
html = (html.replace("<script>/*__XLSX__*/</script>", "<script>" + xlsx + "</script>", 1)
            .replace("<script>/*__PPTX__*/</script>", "<script>" + pptx + "</script>", 1)
            .replace("/*__BG__*/", bg, 1))
(root / "index.html").write_text(html, encoding="utf8")
print("index.html 已更新")
