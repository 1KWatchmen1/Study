"""基于 Prophet 的时间序列预测脚本

用法示例：
python src/forecast.py --data data/sample_timeseries.csv --periods 30 --output results/forecast.csv --plot results/forecast.png
"""

import os
import argparse
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt


def check_import_prophet():
    try:
        # Prophet 在新版包名为 prophet
        from prophet import Prophet
        return Prophet
    except Exception as e:
        return None


def prepare_data(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    # 期望列名为 ds（日期字符串）与 y（数值）
    if 'ds' not in df.columns or 'y' not in df.columns:
        raise ValueError("输入 CSV 必须包含 'ds' 和 'y' 两列，分别为日期和值。")
    # 将 ds 转为 datetime
    df['ds'] = pd.to_datetime(df['ds'])
    return df[['ds', 'y']]


def run_forecast(input_csv: str, periods: int, freq: str, out_csv: str, out_plot: str):
    Prophet = check_import_prophet()
    if Prophet is None:
        raise ImportError(
            "无法导入 prophet。请先安装依赖：pip install prophet（或参阅 README 中的安装说明）。")

    df = prepare_data(input_csv)
    m = Prophet()
    m.fit(df)

    future = m.make_future_dataframe(periods=periods, freq=freq)
    forecast = m.predict(future)

    # 保存预测表
    os.makedirs(os.path.dirname(out_csv) or '.', exist_ok=True)
    forecast.to_csv(out_csv, index=False)

    # 绘图并保存
    os.makedirs(os.path.dirname(out_plot) or '.', exist_ok=True)
    fig = m.plot(forecast)
    fig.savefig(out_plot)
    plt.close(fig)

    return forecast


def main():
    parser = argparse.ArgumentParser(description='基于 Prophet 的时间序列预测')
    parser.add_argument('--data', required=True, help='输入 CSV（包含 ds,y 列）')
    parser.add_argument('--periods', type=int, default=30, help='向前预测周期数量')
    parser.add_argument('--freq', default='D', help='频率，例如 D（日）、W（周）')
    parser.add_argument('--output', default='results/forecast.csv', help='预测输出 CSV 路径')
    parser.add_argument('--plot', default='results/forecast.png', help='预测图像输出路径')

    args = parser.parse_args()

    try:
        forecast = run_forecast(args.data, args.periods, args.freq, args.output, args.plot)
        print(f"预测完成，结果已保存到 {args.output}，图像已保存到 {args.plot}")
    except Exception as e:
        print("运行出错:", e)


if __name__ == '__main__':
    main()
