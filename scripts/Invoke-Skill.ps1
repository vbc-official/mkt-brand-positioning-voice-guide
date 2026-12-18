<#
.SYNOPSIS
PowerShell runner for standalone skill repository mkt-brand-positioning-voice-guide.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/mkt-brand-positioning-voice-guide'
)

$ErrorActionPreference = 'Stop'
$SkillId = '151'
$SkillSlug = 'mkt-brand-positioning-voice-guide'
$RepoUrl = 'https://github.com/vbc-official/mkt-brand-positioning-voice-guide.git'

$RequiredInputs = @(
    @{ Field = 'Thông tin doanh nghiệp & Sản phẩm'; Detail = 'Ngành hàng, danh mục sản phẩm/dịch vụ chủ lực, lợi thế cạnh tranh (USP/RTB) và mức giá.' },
    @{ Field = 'Chân dung khách hàng mục tiêu'; Detail = 'Nhân khẩu học, nỗi đau (Pain Points), động lực mua hàng và ngôn ngữ đời thường khách hàng sử dụng.' },
    @{ Field = 'Bối cảnh cạnh tranh'; Detail = '3-5 đối thủ trực tiếp, cách họ đang định vị và khoảng trống thị trường chưa được khai thác.' },
    @{ Field = 'Tầm nhìn, Sứ mệnh & Tính cách mong muốn'; Detail = '3-5 tính từ mô tả hình mẫu thương hiệu (ví dụ: Chuyên gia tận tâm, Trẻ trung thực tế, Sang trọng tối giản).' },
    @{ Field = 'Kênh truyền thông chính'; Detail = 'Website, Facebook, TikTok, Zalo OA, Email hoặc bao bì để phân bổ sắc thái giọng điệu theo ngữ cảnh.' }
)
$Checklist = @(
    'Bản Tuyên ngôn định vị thương hiệu (Positioning Statement) và Bộ 3 trụ cột giá trị cốt lõi.',
    'Ma trận Brand Voice 4 đặc tính (kèm ranh giới Nên/Không nên) và Ma trận Tone theo 5 ngữ cảnh.',
    'Bảng Từ điển thương hiệu (Từ khóa ưu tiên, Cách xưng hô, Danh sách từ cấm dùng).',
    'Bộ 5 mẫu nội dung đối chiếu Trước - Sau áp dụng thực tế cho Web, Social và CSKH.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Xây dựng Định vị thương hiệu và Tài liệu Giọng văn (Brand Voice)'
            Category = 'SEO, Nội dung, Social & Thương hiệu'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
