# AutoZip 資料夾批次壓縮工具

這是一個 Python 自動化腳本，用於掃描指定目錄下的所有資料夾，並呼叫 7-Zip 將它們個別壓縮成 `.7z` 檔案。

## 功能特點

- **自動搜尋**：自動列出指定路徑下的所有資料夾。
- **批次處理**：依序處理每個資料夾，無需手動操作。
- **進度顯示**：顯示目前處理的資料夾順序，並透過 7-Zip 原生介面顯示壓縮百分比進度。

## 環境需求

- Python 3.x
- 7-Zip (需安裝並確認 `7z.exe` 路徑)

## 使用方式

1. 開啟 `autozip.py`。
2. 修改以下變數以符合您的環境：
   ```python
   # 指定搜尋路徑
   input_path = r"D:\Downloads\comics\您的資料夾"
   
   # 指定輸出路徑
   output_path = r"D:\Downloads\comics\您的資料夾"
   
   # 指定 7-Zip 執行檔路徑
   seven_zip_path = r"C:\Program Files\7-Zip\7z.exe"
   ```
3. 執行腳本：
   ```bash
   python autozip.py
   ```