import json
import time
import math

# 意図的にCPUを消費する重い計算処理
def cpu_intensive_task():
    start_time = time.time()
    result = 0
    # 1から100万までの平方根を合計する無意味な計算
    for i in range(1, 1_000_000):
        result += math.sqrt(i)

    end_time = time.time()
    print(f"重い処理にかかった時間: {end_time - start_time:.4f}秒")
    return result

# こちらは軽い処理
def lightweight_task():
    time.sleep(0.1) # 0.1秒待機
    return "軽い処理が完了"

def lambda_handler(event, context):
    print("関数の実行を開始します。")

    heavy_result = cpu_intensive_task()
    light_result = lightweight_task()

    print("関数の実行が完了しました。")

    return {
        'statusCode': 200,
        'body': json.dumps(f"Heavy task result starts with: {str(heavy_result)[:10]}, Light task says: {light_result}")
    }