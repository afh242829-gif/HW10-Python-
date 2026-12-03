# ==============================================================================
# HW10 第 4 題：清理素材點擊資料並產生排名
# 檔案名稱：q4_click_pipeline.py
# ==============================================================================

def select_clicks(raw_clicks, min_clicks=10):
    """
    使用 map、filter 與 lambda 清理點擊字串資料並篩選達標紀錄。
    
    參數：
        raw_clicks (list): 原始點擊數字串串列
        min_clicks (int): 最低合格點擊門檻（預設 10）
    回傳：
        tuple: (numbers, qualified)
               numbers 為清理後的完整整數串列
               qualified 為大於或等於 min_clicks 的整數串列
    """
    # 1. map() 搭配 lambda 去掉每筆文字頭尾空白
    stripped = map(lambda item: item.strip(), raw_clicks)
    
    # 2. filter(None, ...) 刪掉空字串（"0" 為非空字串會保留）
    non_empty = filter(None, stripped)
    
    # 3. map(int, ...) 轉整數並以 list() 保存
    numbers = list(map(int, non_empty))
    
    # 4. filter() 搭配 lambda 篩選出大於或等於 min_clicks 的項目
    qualified = list(filter(lambda x: x >= min_clicks, numbers))
    
    return (numbers, qualified)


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

    # 建立素材點擊原始資料與個人門檻
    raw_clicks = [str(10 + a), "0", "", " " + str(5 + b) + " ",
                  "   ", str(15 + c), str(5 + b)]
    min_clicks = 5 + b

    # 執行個人門檻篩選
    numbers, qualified = select_clicks(raw_clicks, min_clicks=min_clicks)

    print(f"學號：{student_id}")
    print(f"點擊門檻：{min_clicks}")
    print(f"清理結果：{numbers}")
    print(f"合格結果：{qualified}")
    print(f"合格筆數：{len(qualified)}")
    print(f"合格合計：{sum(qualified)}")

    # 由大到小排序並印出排名
    ranked = sorted(qualified, reverse=True)
    for rank, count in enumerate(ranked, start=1):
        print(f"第{rank}名：{count}次")

    # 門檻 100 測試
    _, qualified_100 = select_clicks(raw_clicks, min_clicks=100)
    print(f"門檻100合格結果：{qualified_100}")
    print(f"門檻100合格筆數：{len(qualified_100)}")
    print(f"門檻100合格合計：{sum(qualified_100)}")
    if not qualified_100:
        print("無符合門檻的素材")