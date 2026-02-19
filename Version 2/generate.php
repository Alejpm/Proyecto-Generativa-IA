<?php
ini_set('display_errors', 1);
error_reporting(E_ALL);

require "config.php";

$platform = $_POST['platform'];
$theme = escapeshellarg($_POST['theme']);
$style = escapeshellarg($_POST['style']);
$colors = escapeshellarg($_POST['colors']);
$text = escapeshellarg($_POST['main_text']);

$timestamp = time();
$output_file = "uploads/banner_$timestamp.png";

$python = "C:\Users\aleja\banner_env\Scripts\python.exe";
$script = "ia/generate_banner.py";

$command = "$python $script --platform $platform --theme $theme --style $style --colors $colors --text $text --output $output_file";

exec($command, $output, $result);

if ($result !== 0) {
    echo "<h2>Error generando banner</h2>";
    echo "<pre>";
    print_r($output);
    echo "</pre>";
    exit;
}

$stmt = $conexion->prepare("INSERT INTO banners (filename, platform, theme, style, colors, text_main) VALUES (?, ?, ?, ?, ?, ?)");
$stmt->bind_param("ssssss", $output_file, $_POST['platform'], $_POST['theme'], $_POST['style'], $_POST['colors'], $_POST['main_text']);
$stmt->execute();

$stmt->close();
$conexion->close();

echo "<h2>Banner generado correctamente</h2>";
echo "<img src='$output_file' style='max-width:100%;'><br><br>";
echo "<a href='index.php'>Volver</a>";
?>

