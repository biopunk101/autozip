import os
import subprocess


def search_and_compress(input_path, output_path, seven_zip_path):
    # 搜尋特定路徑內的資料夾
    folders = [f for f in os.listdir(
        input_path) if os.path.isdir(os.path.join(input_path, f))]

    print("找到的資料夾：")
    for folder in folders:
        print(folder)
        folder_path = os.path.join(input_path, folder)

        # 指定輸出的壓縮檔案路徑
        zip_file = os.path.join(input_path, f"{folder}.7z")

        command = f'"{seven_zip_path}" a "{zip_file}" "{folder_path}"'

        print(f"開始壓縮 {folder_path}...")

        # 執行7zip並印出除錯訊息
        result = subprocess.run(command, shell=True,
                                capture_output=True, text=True)

        # 印出7zip執行的輸出訊息
        print(result.stdout)

        print(f"{folder} 已壓縮完成")


if __name__ == "__main__":
    # 指定搜尋路徑
    input_path = r"D:\Downloads\comics\怪博士與機器娃娃"

    # 指定輸出路徑，請確保路徑不包含空格
    output_path = r"D:\Downloads\comics\怪博士與機器娃娃"

    # 指定7zip的完整路徑
    seven_zip_path = r"C:\Program Files\7-Zip\7z.exe"

    # 執行搜尋和壓縮
    search_and_compress(input_path, input_path, seven_zip_path)
