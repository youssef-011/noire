# Local Windows Imaging Component worker for storefront.import_photos.
param([Parameter(Mandatory)][string] $Work)
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName PresentationCore
$jobs = Get-Content -LiteralPath (Join-Path $Work 'jobs.json') -Raw | ConvertFrom-Json

foreach ($job in $jobs) {
    $source = [IO.File]::OpenRead((Join-Path $Work $job.file))
    try {
        $decoder = [Windows.Media.Imaging.JpegBitmapDecoder]::new(
            $source, [Windows.Media.Imaging.BitmapCreateOptions]::IgnoreColorProfile,
            [Windows.Media.Imaging.BitmapCacheOption]::OnDemand)
        $image = $decoder.Frames[0]
        if ($image.PixelWidth -ne $job.master[0] -or $image.PixelHeight -ne $job.master[1]) {
            throw "Expected $($job.master[0]) x $($job.master[1]) pixels."
        }
        if ($image.Metadata) {
            $orientation = $image.Metadata.GetQuery('/app1/ifd/{ushort=274}')
            if ($orientation -and $orientation -ne 1) { throw 'Export upright without EXIF rotation.' }
        }
        # Work from decoded pixels only. Do not copy embedded previews, GPS or EXIF.
        $rgb = [Windows.Media.Imaging.FormatConvertedBitmap]::new(
            $image, [Windows.Media.PixelFormats]::Bgr24, $null, 0)
        $stride = $image.PixelWidth * 3
        $pixels = [byte[]]::new($stride * $image.PixelHeight)
        $rgb.CopyPixels($pixels, $stride, 0)
        $master = [Windows.Media.Imaging.BitmapSource]::Create(
            $image.PixelWidth, $image.PixelHeight, 96, 96, [Windows.Media.PixelFormats]::Bgr24,
            $null, $pixels, $stride)
        foreach ($item in $job.outputs) {
            $width = [int]$item[1]
            $height = [int]$item[2]
            $frame = $master
            if ($width -eq $height) {
                $side = $master.PixelWidth
                $rect = [Windows.Int32Rect]::new(0, ($master.PixelHeight - $side) / 2, $side, $side)
                $frame = [Windows.Media.Imaging.CroppedBitmap]::new($master, $rect)
            }
            $ratio = $width / $frame.PixelWidth
            if ($ratio -lt 1) {
                $frame = [Windows.Media.Imaging.TransformedBitmap]::new(
                    $frame, [Windows.Media.ScaleTransform]::new($ratio, $ratio))
            }
            if ($frame.PixelWidth -ne $width -or $frame.PixelHeight -ne $height) {
                throw 'Unexpected derivative dimensions.'
            }
            $encoder = [Windows.Media.Imaging.JpegBitmapEncoder]::new()
            $encoder.QualityLevel = 87
            $encoder.Frames.Add([Windows.Media.Imaging.BitmapFrame]::Create($frame))
            $path = Join-Path (Join-Path $Work $job.slug) $item[0]
            $target = [IO.File]::Open($path, [IO.FileMode]::CreateNew)
            try { $encoder.Save($target) } finally { $target.Dispose() }
        }
    } catch {
        throw "$($job.file): $($_.Exception.Message)"
    } finally {
        $source.Dispose()
    }
}
