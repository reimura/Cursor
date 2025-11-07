import pandas as pd
import numpy as np

# CSVファイルを読み込み
df = pd.read_csv('取引実績2024-2025_SRL.csv')

# 基本統計情報
print('=== SRL社取引実績分析 ===')
print(f'総プロジェクト数: {len(df)}')
print(f'期間: {df["会計年月"].min()} ～ {df["会計年月"].max()}')

# 売上高の分析
print('\n=== 売上高分析 ===')
print(f'総売上高: {df["完成売上高"].sum():,}円')
print(f'平均月次売上高: {df["完成売上高"].mean():,.0f}円')
print(f'最大月次売上高: {df["完成売上高"].max():,}円')

# 利益率の分析
print('\n=== 利益率分析 ===')
print(f'平均利益率: {df["利益率"].mean():.2f}%')
print(f'最高利益率: {df["利益率"].max():.2f}%')
print(f'最低利益率: {df["利益率"].min():.2f}%')

# プロジェクト別分析
print('\n=== プロジェクト別分析 ===')
project_summary = df.groupby('プロジェクト名称').agg({
    '完成売上高': 'sum',
    '利益率': 'mean',
    'PJ': 'count'
}).round(2)
project_summary.columns = ['総売上高', '平均利益率', '月数']
print(project_summary.sort_values('総売上高', ascending=False))

# 年度別分析
print('\n=== 年度別分析 ===')
yearly_summary = df.groupby('期').agg({
    '完成売上高': 'sum',
    '利益率': 'mean'
}).round(2)
print(yearly_summary)
