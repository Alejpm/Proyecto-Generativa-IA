<?php
require "config.php";

$result = $conexion->query("SELECT * FROM banners ORDER BY created_at DESC");
?>

<!DOCTYPE html>
<html>
<head>
<title>Admin Banners</title>
<style>
body { font-family: Arial; background:#111; color:white; text-align:center; }
img { max-width:400px; margin:10px; }
</style>
</head>
<body>

<h1>Banners Generados</h1>

<?php while($row = $result->fetch_assoc()): ?>
    <div>
        <h3><?php echo $row['theme']; ?> (<?php echo $row['platform']; ?>)</h3>
        <img src="<?php echo $row['filename']; ?>">
        <p><?php echo $row['created_at']; ?></p>
    </div>
<?php endwhile; ?>

</body>
</html>

