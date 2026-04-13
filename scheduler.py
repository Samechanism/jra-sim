# --- scheduler.py ---
import datetime
import time

def execute_pre_process(race):
    print(f"★【20分前処理実行】{race['venue']}{race['race_no']}R のデータを取得し、Excelに書き込みます。")

def execute_post_process_and_buy(race):
    print(f"🔥【直前判定＆購入実行】{race['venue']}{race['race_no']}R の最終オッズを取得。判定が★BUYなら購入します！")

def run_monitoring(schedule):
    """
    指定されたスケジュールに基づき、1日中監視を続けるエンジン
    """
    print(f"[{datetime.datetime.now()}] 監視エンジンを始動しました。")
    
    while True:
        now = datetime.datetime.now()
        for race in schedule:
            # "10:00" などの文字列を今日のdatetimeオブジェクトに変換
            hour, minute = map(int, race["post_time"].split(":"))
            post_time = now.replace(hour=hour, minute=minute, second=0, microsecond=0)
            
            # --- 20分前タスク (19分前〜20分前の間にいれば実行) ---
            pre_limit = post_time - datetime.timedelta(minutes=20)
            if pre_limit <= now < (pre_limit + datetime.timedelta(minutes=1)):
                if not race.get("pre_done"):
                    execute_pre_process(race)
                    race["pre_done"] = True
            
            # --- 3.5分前タスク (3分前〜3.5分前の間にいれば実行) ---
            post_limit = post_time - datetime.timedelta(minutes=3, seconds=30)
            if post_limit <= now < (post_limit + datetime.timedelta(seconds=30)):
                if not race.get("post_done"):
                    execute_post_process_and_buy(race)
                    race["post_done"] = True

        time.sleep(10)
        print(f"[{datetime.datetime.now()}] 監視エンジンは正常に動作中...")

if __name__ == "__main__":
    # 1. まずは今日のスケジュールを組み立てる（本来はJRA-VANから取得）
    todays_schedule = [
        {"venue": "中山", "race_no": 1, "post_time": "10:00"},
        {"venue": "中山", "race_no": 4, "post_time": "12:15"},
        {"venue": "阪神", "race_no": 11, "post_time": "15:35"},
    ]
    
    # 2. 監視を開始する
    run_monitoring(todays_schedule)