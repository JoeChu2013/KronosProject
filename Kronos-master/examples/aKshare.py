import akshare as ak
import pandas as pd
import os
from datetime import datetime

# 创建保存数据的文件夹
data_dir = "stock_data"
os.makedirs(data_dir, exist_ok=True)

# 股票代码列表
stock_codes = ["300260", "603882", "002602"]

# 日期范围
start_date = "20230101"
end_date = "20251016"

# 下载日交易数据
def download_daily_data(stock_codes, start_date, end_date):
    print("正在下载日交易数据...")
    for code in stock_codes:
        try:
            # 判断股票所属市场
            if code.startswith("6"):
                full_code = f"sh{code}"
            else:
                full_code = f"sz{code}"
                
            # 使用 stock_zh_a_hist 获取日交易数据
            df = ak.stock_zh_a_hist(symbol=code, period="daily", 
                                    start_date=start_date, end_date=end_date, 
                                    adjust="qfq")
            
            # 保存为CSV
            file_path = os.path.join(data_dir, f"{code}_daily_data.csv")
            df.to_csv(file_path, index=False, encoding="utf-8-sig")
            print(f"股票 {code} 的日交易数据已保存至 {file_path}")
        except Exception as e:
            print(f"下载股票 {code} 的日交易数据时出错: {e}")

# 下载资产负债表数据
def download_balance_sheet(stock_codes):
    print("\n正在下载资产负债表数据...")
    for code in stock_codes:
        try:
            # 判断股票所属市场
            if code.startswith("6"):
                full_code = f"SH{code}"
            else:
                full_code = f"SZ{code}"
                
            # 使用 stock_balance_sheet_by_yearly_em 获取年度资产负债表
            df = ak.stock_balance_sheet_by_yearly_em(symbol=full_code)
            
            # 检查是否有数据
            if df.empty:
                print(f"警告: 股票 {code} 没有资产负债表数据")
                continue
                
            # 筛选可用的年份数据，不限制特定年份
            # 保存为CSV
            file_path = os.path.join(data_dir, f"{code}_balance_sheet.csv")
            df.to_csv(file_path, index=True, encoding="utf-8-sig")
            print(f"股票 {code} 的资产负债表数据已保存至 {file_path}")
        except Exception as e:
            print(f"下载股票 {code} 的资产负债表数据时出错: {e}")

# 下载利润表数据
def download_profit_sheet(stock_codes):
    print("\n正在下载利润表数据...")
    for code in stock_codes:
        try:
            # 判断股票所属市场
            if code.startswith("6"):
                full_code = f"SH{code}"
            else:
                full_code = f"SZ{code}"
                
            # 使用 stock_profit_sheet_by_yearly_em 获取年度利润表
            df = ak.stock_profit_sheet_by_yearly_em(symbol=full_code)
            
            # 检查是否有数据
            if df.empty:
                print(f"警告: 股票 {code} 没有利润表数据")
                continue
                
            # 筛选可用的年份数据，不限制特定年份
            # 保存为CSV
            file_path = os.path.join(data_dir, f"{code}_profit_sheet.csv")
            df.to_csv(file_path, index=True, encoding="utf-8-sig")
            print(f"股票 {code} 的利润表数据已保存至 {file_path}")
        except Exception as e:
            print(f"下载股票 {code} 的利润表数据时出错: {e}")

# 执行下载任务
if __name__ == "__main__":
    print(f"开始下载 {', '.join(stock_codes)} 的股票数据和财务报表...\n")
    
    # 下载日交易数据
    download_daily_data(stock_codes, start_date, end_date)
    
    # 下载资产负债表数据
    download_balance_sheet(stock_codes)
    
    # 下载利润表数据
    download_profit_sheet(stock_codes)
    
    print("\n所有数据下载完成！数据已保存在 stock_data 文件夹中。")