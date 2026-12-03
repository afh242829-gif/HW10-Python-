# ==============================================================================
# HW10 第 2 題：整理兩場電子報活動的個人優惠碼
# 檔案名稱：q2_coupon_codes.py
# ==============================================================================

def collect_codes(raw_codes, saved=None):
    """
    清理原始優惠碼並與既有已儲存優惠碼合併（去重複、保留首次出現順序）。
    
    參數：
        raw_codes (list): 原始優惠碼字串串列
        saved (list, optional): 既有的優惠碼串列，預設為 None
    回傳：
        list: 整理後的全新優惠碼串列（不修改原傳入串列）
    """
    # 若未傳入 saved，從新的空串列開始；若有傳入，建立副本避免修改原串列
    if saved is None:
        result = []
    else:
        result = list(saved)

    # 逐筆清理 raw_codes 並依序加入（僅保留首次出現）
    for code in raw_codes:
        cleaned = code.strip().upper()
        if cleaned != "" and cleaned not in result:
            result.append(cleaned)

    return result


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

    # 建立兩場活動的原始資料
    saved = ["BASE"]
    raw_a = [" welcome" + tail + " ", "vip" + tail, "",
             "WELCOME" + tail, "   "]
    raw_b = [" new" + tail + " ", " welcome" + tail + " "]

    # 依序呼叫函式進行整理
    activity_a = collect_codes(raw_a, saved=saved)
    activity_b = collect_codes(raw_b)

    # 輸出結果與驗證原資料未被修改
    print(f"學號：{student_id}")
    print(f"活動A：{activity_a}")
    print(f"活動B：{activity_b}")
    print(f"原始saved：{saved}")
    print(f"原始raw_a：{raw_a}")

    # 空資料測試
    empty_result = collect_codes([])
    print(f"空資料：{empty_result}")