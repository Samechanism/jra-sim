import openpyxl
from pathlib import Path

def get_file_path(target_date):
    # data/2026/04/0409.xlsx
    path = Path("data") / target_date.strftime("%Y") / target_date.strftime("%m") / (target_date.strftime("%m%d") + ".xlsx")
    return path

def update_cell(target_date, venue, race_no, horse_no, column_name, value):
    """
    指定した日付・会場・レース・馬番のセルに値を書き込む
    """
    file_path = get_file_path(target_date)
    
    if not file_path.exists():
        print(f"エラー: ファイルが見つかりません -> {file_path}")
        return
    else:
        print(f"ファイルを開きます -> {file_path}")

    wb = openpyxl.load_workbook(file_path)
    
    if venue not in wb.sheetnames:
        print(f"エラー: シート '{venue}' が見つかりません。")
        return
        
    ws = wb[venue]

    # --- 行番号の計算（あなたのシートレイアウトに合わせる） ---
    # 1レース18頭 + 区切り1行 = 20行ピッチ
    # 1Rの1番は2行目、2Rの1番は22行目... (228行目まで入力した設定に基づく)
    start_row = (race_no - 1) * 20 + 2 
    target_row = start_row + (horse_no - 1)

    # 書き込み
    ws[f"{column_name}{target_row}"] = value
    
    # 保存
    wb.save(file_path)
    print(f"[{venue} {race_no}R] 馬番{horse_no} {column_name}列に {value} を入力完了")

# --- テスト実行部 ---
if __name__ == "__main__":
    from datetime import datetime
    
    # 1. 今日の日付を設定
    today = datetime.now()
    
    # 2. テストデータの入力（D列: Win_pre / F列: Win_post）
    # 例：今日の中山11R、馬番1の大口購入シミュレーション
    update_cell(today, "中山", 1, 1, "D", 5.4) # 20分前単勝
    update_cell(today, "中山", 1, 1, "F", 8.2)  # 3分前単勝