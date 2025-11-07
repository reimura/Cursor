import pandas as pd
import numpy as np

# CSVファイルを読み込み（タブ区切り）
df = pd.read_csv('取引実績2024-2025_SRL.csv', sep='\t')

# 年度別の詳細分析
print('=== 2024年取引実績 ===')
df_2024 = df[df['会計年月'].str.startswith('2024')]
print(f'総売上高: {df_2024["完成売上高"].sum():,}円')
print(f'平均利益率: {df_2024["利益率"].mean():.2f}%')
print(f'プロジェクト数: {len(df_2024)}')

print('\n=== 2025年取引実績 ===')
df_2025 = df[df['会計年月'].str.startswith('2025')]
print(f'総売上高: {df_2025["完成売上高"].sum():,}円')
print(f'平均利益率: {df_2025["利益率"].mean():.2f}%')
print(f'プロジェクト数: {len(df_2025)}')

print('\n=== 2024年プロジェクト別 ===')
project_2024 = df_2024.groupby('プロジェクト名称').agg({
    '完成売上高': 'sum',
    '利益率': 'mean'
}).round(2)
project_2024.columns = ['総売上高', '平均利益率']
print(project_2024.sort_values('総売上高', ascending=False))

print('\n=== 2025年プロジェクト別 ===')
project_2025 = df_2025.groupby('プロジェクト名称').agg({
    '完成売上高': 'sum',
    '利益率': 'mean'
}).round(2)
project_2025.columns = ['総売上高', '平均利益率']
print(project_2025.sort_values('総売上高', ascending=False))
