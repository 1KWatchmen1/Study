# Prophet 时间序列预测示例

这是一个使用 Facebook/Meta Prophet（prophet 包）进行时间序列预测的最小示例项目。包含：

- `src/forecast.py`：主脚本，加载 CSV（包含 `ds` 和 `y` 列），训练 Prophet 模型并输出预测结果与图表。
- `data/sample_timeseries.csv`：示例日度时间序列数据（ds,y）。
- `requirements.txt`：建议的 Python 依赖。

快速开始

1. (可选) 创建虚拟环境：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. 安装依赖：

```powershell
pip install -r requirements.txt
```

注意：在某些平台上，`prophet` 依赖于 `pystan` 或 `cmdstanpy`，安装可能需要编译工具或额外步骤。若遇到安装问题，请参考官方文档：https://facebook.github.io/prophet/ 或 https://pypi.org/project/prophet/

3. 运行示例：

```powershell
python src\forecast.py --data data\sample_timeseries.csv --periods 30 --output results\forecast.csv --plot results\forecast.png
```

这会在 `results/` 目录中生成 `forecast.csv`（包含未来预测）和 `forecast.png`（预测图）。

文件说明

- `src/forecast.py`：带 CLI 的可复用脚本，异常处理良好；如果 `prophet` 未安装，会给出友好提示。
- `data/sample_timeseries.csv`：示例数据，可替换为你自己的时间序列（必须包含 `ds` 和 `y` 列）。

下一步建议

- 若你想，我可以尝试在当前环境中安装并运行示例（需要你确认是否允许安装包）。
- 我还能为项目添加单元测试（使用 `pytest`）或 Jupyter Notebook 的可交互示例。
