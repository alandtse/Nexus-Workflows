Describe "distribute-secrets.ps1" {
    BeforeAll {
        $global:distributePath = (Join-Path -Path $PSScriptRoot -ChildPath "../scripts/distribute-secrets.ps1" | Resolve-Path).Path
        $script:savedToken = $env:GH_TOKEN

        function global:gh {
            $global:ghCalls += ($args -join " ")
            $global:LASTEXITCODE = 0
            if ($args[1] -eq $global:ghFailOn) { $global:LASTEXITCODE = 1; return }
            if ($args[1] -eq "list") { '[]' }
        }

        function Invoke-Distribute {
            param($ApiKey = "test-key", [switch]$DryRun)
            $global:LASTEXITCODE = 0
            & $global:distributePath -ReposJson '["test-user/mod"]' -ApiKey $ApiKey -DryRun:$DryRun *> $null
            return $LASTEXITCODE
        }
    }

    BeforeEach {
        $env:GH_TOKEN = "test-token"
        $global:ghCalls = @()
        $global:ghFailOn = $null
    }

    AfterAll {
        $env:GH_TOKEN = $script:savedToken
        Remove-Item function:global:gh
        Remove-Variable ghCalls, ghFailOn -Scope Global
    }

    It "Writes only the API key" {
        Invoke-Distribute | Should -Be 0

        @($global:ghCalls -match "secret set").Count | Should -Be 1
        $global:ghCalls -match "secret set UNEX_APIKEY" | Should -Not -BeNullOrEmpty
    }

    It "Fails without writing when the API key is empty" {
        Invoke-Distribute -ApiKey "" | Should -Be 1

        $global:ghCalls | Should -BeNullOrEmpty
    }

    It "Allows a dry run without an API key" {
        Invoke-Distribute -ApiKey "" -DryRun | Should -Be 0
    }

    It "Fails when gh secret <verb> fails" -ForEach @(@{ verb = "list" }, @{ verb = "set" }) {
        $global:ghFailOn = $verb

        Invoke-Distribute | Should -Be 1
    }
}
