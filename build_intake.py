"""把 src/intake.html 與 ExcelJS 合併成單一檔案 intake/index.html。
使用方式：npm install 之後執行 python3 build_intake.py
"""
import pathlib
root = pathlib.Path(__file__).parent
js = (root / "node_modules/exceljs/dist/exceljs.min.js").read_text(encoding="utf8").replace("</script", "<\\/script")
html = (root / "src/intake.html").read_text(encoding="utf8").replace("/*__EXCELJS__*/", js, 1)
out = root / "intake/index.html"
out.parent.mkdir(exist_ok=True)
out.write_text(html, encoding="utf8")
print("intake/index.html 已更新")
