import datetime

def setup_jvlink(jv_link):
    """JV-Linkの接続確認"""
    # 2: リアルタイム系データ, "UNKNOWN": プログラムID（任意）
    result = jv_link.JVInit("UNKNOWN")
    return result == 0

def fetch_todays_schedule(jv_link):
    """JV-Linkから本日の全レース・発走時刻を取得する"""
    print("⏳ JRA-VANから本日のスケジュールを読み込み中...")
    
    # 構造確認用のテストデータ
    schedule = [
        {"venue": "中山", "race_no": 1, "post_time": "10:00"},
        {"venue": "中山", "race_no": 11, "post_time": "15:45"},
    ]
    return schedule