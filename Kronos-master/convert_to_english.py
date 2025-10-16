import pandas as pd
import os
import glob

# 股票日线数据的中英文列名映射
daily_columns_map = {
    '日期': 'timestamps',
    '股票代码': 'stock_code',
    '开盘': 'open',
    '收盘': 'close',
    '最高': 'high',
    '最低': 'low',
    '成交量': 'volume',
    '成交额': 'amount',
    '振幅': 'amplitude',
    '涨跌幅': 'change_percent',
    '涨跌额': 'change_amount',
    '换手率': 'turnover_rate'
}

# 数据目录
data_dir = "stock_data"

# 处理所有CSV文件
def convert_csv_headers():
    # 获取所有CSV文件路径
    csv_files = glob.glob(os.path.join(data_dir, "*.csv"))
    
    for file_path in csv_files:
        file_name = os.path.basename(file_path)
        print(f"处理文件: {file_name}")
        
        try:
            # 读取CSV文件
            df = pd.read_csv(file_path, encoding="utf-8-sig")
            
            # 根据文件类型进行不同处理
            if "daily_data" in file_name:
                # 日线数据文件 - 使用映射转换列名
                df.rename(columns=daily_columns_map, inplace=True)
            elif "balance_sheet" in file_name or "profit_sheet" in file_name:
                # 资产负债表和利润表 - 列名已经是英文，不需要转换
                pass
            
            # 保存转换后的文件
            df.to_csv(file_path, index=False, encoding="utf-8-sig")
            print(f"文件 {file_name} 已成功转换")
            
        except Exception as e:
            print(f"处理文件 {file_name} 时出错: {e}")

if __name__ == "__main__":
    print("开始转换CSV文件列名为英文...")
    convert_csv_headers()
    print("转换完成！")