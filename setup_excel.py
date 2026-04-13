import pandas as pd
import shutil
import os
from datetime import datetime
from openpyxl import load_workbook

# --- 設定 ---
TEMPLATE_FILE = "template.xlsx"
VENUES = ["中山", "阪神", "福島"]

def create_sim_file():
    # 1. 今日の日付から「年」と「月」を取得
    now = datetime.now()
    year_str = now.strftime("%Y")
    month_str = now.strftime("%m")
    date_str = now.strftime("%m%d")

    # 2. 保存先フォルダのパスを作成 (data/年/月)
    # 例: data/2026/04
    save_dir = os.path.join("data", year_str, month_str)
    print(f"1. 保存先フォルダのパス: {save_dir}")
    
    # フォルダがなければ作成する（makedirsは中間フォルダも全部作ってくれます）
    os.makedirs(save_dir, exist_ok=True)

    # 3. ファイル名と保存フルパスを決定
    output_filename = f"{date_str}.xlsx"
    save_path = os.path.join(save_dir, output_filename)

    # 4. テンプレートをコピー
    if not os.path.exists(TEMPLATE_FILE):
        print(f"エラー: {TEMPLATE_FILE} が見つかりません。プロジェクト直下に置いてください。")
        return
    
    shutil.copy(TEMPLATE_FILE, save_path)
    print(f"1. フォルダを作成し、ファイルを保存しました: {save_path}")

    # 5. 各会場のシートを追加
    with pd.ExcelWriter(save_path, engine='openpyxl', mode='a', if_sheet_exists='replace') as writer:
        df_template = pd.read_excel(TEMPLATE_FILE, sheet_name='Template')
        for venue in VENUES:
            df_template.to_excel(writer, sheet_name=venue, index=False)
            print(f"   - シート '{venue}' を追加完了")

    # --- ここから「Template」シートの削除処理 ---
    wb = load_workbook(save_path)
    if 'Template' in wb.sheetnames:
        # シートが1枚しかない状態で消そうとするとエラーになるため、
        # 他のシート（中山など）が作成されていることを確認してから消す
        if len(wb.sheetnames) > 1:
            del wb['Template']
            wb.save(save_path)
            print("2. 不要な 'Template' シートを削除しました。")
            
    print(f"\n完了！保存先: {save_path}")

if __name__ == "__main__":
    create_sim_file()