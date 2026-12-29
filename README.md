# HDL-LDL Tools Box：Excel → PPT 統計表格產生器

上傳收案 Excel，依欄位自動計算「分類／人數／百分比」，並產生套用醫院範本樣式的 PowerPoint，包含表格、長條圖與圓餅圖。

- 所有計算都在使用者的瀏覽器內完成，Excel 資料不會上傳到任何伺服器。
- `index.html` 是單一檔案，不需網路也能直接用瀏覽器打開。
- 表格設定會存在瀏覽器裡；也可以用「匯出設定檔／匯入設定檔」在不同電腦間共用。

## 預設內容
1. 基本人口學特徵（性別、年齡層）
2. BMI、總膽固醇
3. 三酸甘油酯、LDL
4. HbA1c、Lp(a)
5. 用藥史、DLCN、家族史
6. 基因檢測結果分組（含長條圖）
7. FH 基因變異類型
8. FH 基因變異圓餅圖

## 修改與更新
- 網頁原始碼在 `src/app.html`。
- 修改後執行：`npm install`，再執行 `python3 build.py`，會重新產生 `index.html`。

## 部署
Vercel 直接部署這個 repository 的根目錄（靜態網站，不需建置指令）。

# 個案收案編碼工具（/intake/）

選擇個案來源並填入收案資料，自動產生個案代碼，可匯入既有《個案管理工作簿》並匯出依來源分類的 Excel。

- 編碼：來源（S 學校篩檢／C 門診篩檢／A 門診成人）＋收案民國年 3 碼－流水號 3 碼－親屬碼（F 父／M 母／S1 手足）。
- 資料只存在使用者的瀏覽器（localStorage），不會上傳。請勿把含個案資料的 Excel 放進這個 repository。
- 原始碼在 `src/intake.html`，修改後執行 `npm install` 與 `python3 build_intake.py`，會重新產生 `intake/index.html`。
