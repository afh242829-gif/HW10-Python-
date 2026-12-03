# ==============================================================================
# HW10 第 1 題：製作自己的廣告成效報表
# 檔案名稱：q1_ad_report.py
# ==============================================================================

def ad_report(impressions, clicks, target=3.0):
    """
    計算單筆廣告的點擊率 (CTR) 並判斷是否達到門檻。
    
    參數：
        impressions (int): 曝光次數
        clicks (int): 點擊次數
        target (float): CTR 達標門檻（百分比，預設 3.0 代表 3%）
    回傳：
        tuple: (ctr, passed)
               若曝光為 0，回傳 (None, False)
    """
    # 處理零曝光情況
    if impressions == 0:
        return (None, False)
    
    # 計算點擊率百分比 (有曝光但零點擊時為 0.0)
    ctr = (clicks / impressions) * 100
    
    # 使用原始未四捨五入的 CTR 判斷是否達標
    passed = ctr >= target
    
    return (ctr, passed)


# ------------------------------------------------------------------------------
# 主程式執行區
# ------------------------------------------------------------------------------
if __name__ == "__main__":
    # 共同設定：讀取完整學號
    student_id = input("請輸入完整學號：").strip().upper()
    tail = student_id[-3:]
    a = int(student_id[-3])
    b = int(student_id[-2])
    c = int(student_id[-1])
    s = a + b + c

    # 建立個人廣告數據與門檻
    ads = [
        ("搜尋廣告", 1000 + 100 * a, 30 + 5 * b),
        ("社群廣告", 1200 + 100 * b, 24 + 4 * c),
        ("影音廣告", 0, 0),
    ]
    target = 2.5 + 0.1 * c

    print(f"學號：{student_id}")
    print(f"CTR門檻：{target:.2f}%")

    passed_count = 0

    # 逐筆呼叫函式並輸出結果
    for ad_name, impressions, clicks in ads:
        ctr, passed = ad_report(impressions, clicks, target=target)
        
        if passed:
            passed_count += 1
            
        if ctr is None:
            ctr_display = "無曝光資料"
        else:
            ctr_display = f"{ctr:.2f}%"
            
        print(f"{ad_name}：曝光={impressions}，點擊={clicks}，CTR={ctr_display}，達標={passed}")

    print(f"達標廣告數：{passed_count}")

    # 驗證預設門檻與零點擊測試
    default_test = ad_report(1000, 30)
    zero_click_test = ad_report(1000, 0)
    print(f"預設門檻測試：{default_test}")
    print(f"零點擊測試：{zero_click_test}")