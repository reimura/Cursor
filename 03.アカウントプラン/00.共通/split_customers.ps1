# 取引実績2024-2025.csvを契約顧客ごとに分割するスクリプト

try {
    # CSVファイルを読み込み
    $csvData = Import-Csv "取引実績2024-2025.csv" -Delimiter "`t"
    Write-Host "CSVファイルを読み込みました。総行数: $($csvData.Count)"

    # 契約顧客ごとにグループ化
    $groupedData = $csvData | Group-Object "契約顧客"
    Write-Host "顧客数: $($groupedData.Count)"

    # 各顧客ごとにファイルを作成
    foreach ($group in $groupedData) {
        $customerName = $group.Name
        $fileName = "取引実績2024-2025_$customerName.csv"
        
        # ヘッダー行を追加してCSVファイルに出力
        $group.Group | Export-Csv $fileName -Delimiter "`t" -NoTypeInformation -Encoding UTF8
        
        Write-Host "作成完了: $fileName (行数: $($group.Count))"
    }

    Write-Host "分割処理が完了しました。"
}
catch {
    Write-Host "エラーが発生しました: $($_.Exception.Message)"
}
